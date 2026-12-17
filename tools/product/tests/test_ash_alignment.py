"""Cross-check the local APS 2.0 profile with the supplied ASH-Model 1.1.0 tables."""

from collections import Counter
import csv
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from tools.product import aps_product

ROOT = Path(__file__).resolve().parents[3]
REFERENCE = ROOT / "tools/product/tests/reference"
DATA = ROOT / "canonical-data/2.0"
VECTORS = ROOT / "conformance/2.0/vectors"


def read_csv(name):
    with (REFERENCE / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def table(name):
    return json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))[name]


class ModelAlignmentTests(unittest.TestCase):
    def test_printed_generators_and_doubly_even_code(self):
        spec = (ROOT / "specs/core/codeword-set.pseudo.md").read_text(encoding="utf-8")
        rows = re.findall(r"^g(\d+) = \(([01](?:, [01]){8})\)", spec, re.MULTILINE)
        self.assertEqual(list("123456"), [label for label, _ in rows])
        g1, g2, g3, g4, g5, g6 = [int(bits.replace(", ", ""), 2) for _, bits in rows]
        self.assertEqual(g5, g2 ^ g3 ^ g4)
        self.assertEqual(g6, g1 ^ g2 ^ g3 ^ g4)
        self.assertEqual(4, len({0, g5, g6, g5 ^ g6}))

        span = {0}
        for generator in (g1, g2, g3, g4):
            span |= {word ^ generator for word in span}
        self.assertEqual(16, len(span))
        self.assertEqual(sorted(f"{word:09b}" for word in span),
                         [row["signature"] for row in table("codewords")])
        self.assertEqual({0: 1, 4: 14, 8: 1}, Counter(word.bit_count() for word in span))
        distances = Counter((x ^ y).bit_count() for x, y in combinations(span, 2))
        self.assertEqual({4: 112, 8: 8}, distances)

    def test_exact_codewords_spec_and_records(self):
        words = [row["codeword"] for row in read_csv("ash-model-codewords.csv")]
        self.assertEqual(tuple(words), aps_product.canonical_codewords())
        self.assertEqual(words, [row["signature"] for row in table("codewords")])
        self.assertEqual(words, [row["codeword_signature"] for row in table("transitions")])
        self.assertEqual(8, sum(word.endswith("1") for word in words))
        self.assertEqual("100110001", words[9])
        self.assertNotIn("100110010", words)
        spec = (ROOT / "specs/core/codeword-set.pseudo.md").read_text(encoding="utf-8")
        enumerated = re.findall(r"^ *\d+ +\(([01](?:, [01]){8})\) +\d+$", spec, re.MULTILINE)
        self.assertEqual(words, [value.replace(", ", "") for value in enumerated])

    def test_restricted_mode_precedes_stable_allowlist(self):
        spec = (ROOT / "specs/core/system-state-classification.pseudo.md").read_text(encoding="utf-8")
        rows = [json.loads(row) for row in (VECTORS / "state-assessments.jsonl").read_text().splitlines()]
        cases = {row["input"]["runtime"]: row for row in rows if "runtime" in row["input"]}
        for mode, category in [("FAILED", "EXTERNAL_ESCALATION_REQUIRED"),
                               ("CONTAINED", "CONTAINMENT_ACTIVE"),
                               ("SAFE_HALT", "TERMINAL_NO_RECOVERY")]:
            self.assertLess(spec.index(f"IF runtime == {mode} THEN"), spec.index("IF current.state_signature IN"))
            self.assertIn(f"IF runtime == {mode} THEN\n        RETURN assessment(class = {mode})", spec)
            row = cases[mode]
            self.assertIn(row["input"]["candidate"], row["input"]["allowed_stable_states"])
            self.assertEqual(row["expected_output"], {"state_class": mode, "category": category})
        self.assertEqual(cases["UNKNOWN"]["expected_output"],
                         {"assessment_blocked": True, "state_class": None, "category": None})

    def test_previous_coordinate_embedding_rejected(self):
        wrong = tuple(c[:7] + c[8] + c[7] for c in aps_product.CODEWORD_SIGNATURES)
        with patch.object(aps_product, "CODEWORD_SIGNATURES", wrong):
            with self.assertRaisesRegex(ValueError, "generator span"):
                aps_product.canonical_math_data()

    def test_verifier_rejects_stale_table_without_count_change(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            aps_product.build_product_tree(root, source_commit=None)
            path = root / "canonical-data/2.0/codewords.json"
            path.write_text(path.read_text().replace("100110001", "100110010"))
            self.assertIn("canonical data content mismatch for codewords",
                          aps_product.verify_product_tree(root)["errors"])

    def test_all_realms_and_reachability_sets(self):
        states = read_csv("ash-state-reference.csv")
        realms = table("realms")
        orbits = table("orbits")
        targets = [json.loads(line) for line in (VECTORS / "reachability.jsonl").read_text().splitlines()]
        self.assertEqual(512, len(states))
        self.assertEqual(32, len(orbits))
        masks = [int(row["codeword"], 2) for row in read_csv("ash-model-codewords.csv")]
        for source, realm, row in zip(states, realms, targets, strict=True):
            x = int(source["index"])
            self.assertEqual(source["bits"], realm["state_signature"])
            self.assertEqual(source["bits"], row["input"]["source_signature"])
            self.assertEqual(f"APS-REALM-{x:03d}", realm["realm_id"])
            orbit = orbits[int(realm["orbit_id"].split("-")[-1])]
            self.assertEqual(source["coset_representative"], orbit["representative_signature"])
            self.assertEqual(orbit["b7"], (x >> 1) & 1)
            expected = sorted(f"{x ^ c:09b}" for c in masks)
            self.assertEqual(expected, [m["state_signature"] for m in orbit["members"]])
            self.assertEqual(expected, row["expected_output"]["reachable_targets"])
            self.assertTrue(all(int(y, 2).bit_count() % 2 == 1 - int(source["integrity_valid"]) for y in expected))

    def test_optional_branch_profile_against_model(self):
        model = json.loads((REFERENCE / "branch-topology.json").read_text())["nodes"]
        topology = aps_product.topology_result(4)
        self.assertEqual(121, len(model))
        self.assertEqual(81, len(topology["leaves"]))
        transitions = table("transitions")
        generators = (14, 13, 11, 9)
        states = {"R": (0, Fraction(1))}
        for node, target in zip(topology["nodes"], model, strict=True):
            path = node["path"]
            self.assertEqual(target["path"], path[1:].replace("/", "").translate(str.maketrans("CPN", "0+-")))
            if node["depth"]:
                x, weight = states[node["parent_path"]]
                action = path[-1]
                level = node["depth"] - 1
                rank = 0 if action == "C" else generators[(level + int(action == "N")) % 4]
                self.assertEqual(f"APS-TRANSITION-CW-{rank:02d}", transitions[rank]["transition_id"])
                states[path] = (x ^ int(transitions[rank]["codeword_signature"], 2),
                                weight / (2 if action == "C" else 4))
            self.assertEqual(target["state"], f"{states[path][0]:09b}")
            self.assertEqual(target["codeword"], target["state"])
            self.assertEqual(target["weight"], states[path][1])

    def test_manifest_requires_real_revision_outside_development(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            aps_product.build_product_tree(root, source_commit=None)
            self.assertEqual([], aps_product.validate_schema_surfaces(root))
            path = root / "product-manifest.json"
            manifest = json.loads(path.read_text())
            manifest["status"] = "RELEASED"
            aps_product.write_json(path, manifest)
            failures = aps_product.validate_schema_surfaces(root)
            self.assertTrue(any("source_commit" in error for error in failures))
            self.assertTrue(any("release_tag" in error for error in failures))
