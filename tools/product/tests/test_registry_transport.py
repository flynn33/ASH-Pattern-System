"""Independent object-level checks for APS 2.0 registry transport and attribution."""

from copy import deepcopy
from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest

from tools.product import aps_product as aps


ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "canonical-data/2.0"
VECTORS = ROOT / "conformance/2.0/vectors"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def wrapper(identifier, data):
    return {"schema_version": "2.0", "product_version": "2.0.0-dev.1", "id": identifier, "data": data}


class RegistryTransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = load(DATA / "codewords.json")
        cls.transitions = load(DATA / "transitions.json")["transitions"]
        cls.schemas = {name: load(ROOT / f"schemas/2.0/{name}.schema.json")
                       for name in ("codeword", "transition-entry", "codeword-set")}

    def check(self, name, value, accepted):
        errors = aps.validate_instance(value, self.schemas[name], name)
        if accepted:
            self.assertEqual([], errors)
        else:
            self.assertTrue(errors, (name, value))

    def test_exact_registry_accepts_all_33_complete_wrappers(self):
        self.check("codeword-set", wrapper("APS-CODEWORD-SET-2.0", self.book), True)
        for i in range(16):
            self.check("codeword", wrapper(f"APS-CW-{i:02d}", self.book["codewords"][i]), True)
            self.check("transition-entry", wrapper(f"APS-TRANSITION-CW-{i:02d}", self.transitions[i]), True)

    def test_retired_masks_and_valid_masks_with_wrong_ids_fail(self):
        retired = 0
        for rank, word in enumerate(self.book["codewords"]):
            ident = f"APS-CW-{rank:02d}"
            transition = self.transitions[rank]
            for wrong in range(16):
                if wrong != rank:
                    self.check("codeword", wrapper(f"APS-CW-{wrong:02d}", word), False)
                    self.check("transition-entry", wrapper(f"APS-TRANSITION-CW-{wrong:02d}", transition), False)
            mask = word["signature"]
            old = mask[:7] + mask[8] + mask[7]
            if old == mask:
                continue
            retired += 1
            changed = {**word, "signature": old, "bits": list(map(int, old))}
            self.check("codeword", wrapper(ident, changed), False)
            self.check("transition-entry", wrapper(transition["transition_id"],
                       {**transition, "codeword_signature": old}), False)
            book = deepcopy(self.book)
            book["codewords"][rank] = changed
            self.check("codeword-set", wrapper("APS-CODEWORD-SET-2.0", book), False)
        self.assertEqual(8, retired)

    def test_malformed_and_inconsistent_records_fail(self):
        good = self.book["codewords"][9]
        self.assertEqual("100110001", good["signature"])
        for payload in ({}, {"signature": "100110001"},
                        {**good, "codeword_id": "APS-CW-08"}, {**good, "ordering_rank": 10},
                        {**good, "bits": [True] + good["bits"][1:]}, {**good, "extra": 1},
                        {**good, "weight": 8}, {**good, "is_identity": 0}):
            self.check("codeword", wrapper("APS-CW-09", payload), False)
        for field, invalid in (("schema_version", "1.0"), ("product_version", "1.0.0-rc.3")):
            self.check("codeword", {**wrapper("APS-CW-09", good), field: invalid}, False)
        book = deepcopy(self.book)
        book["codewords"][9] = book["codewords"][8]
        self.check("codeword-set", wrapper("APS-CODEWORD-SET-2.0", book), False)
        self.check("codeword-set", wrapper("APS-CODEWORD-SET-1.0", self.book), False)

    def test_product_rejects_generic_schema_and_bad_valid_example(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            aps.build_product_tree(root, source_commit=None)
            path = root / "schemas/2.0/codeword.schema.json"
            original = load(path)
            weakened = deepcopy(original)
            weakened.pop("enum")
            weakened["properties"]["data"] = {"type": "object"}
            aps.write_json(path, weakened)
            for failures in (aps.validate_schema_surfaces(root), aps.verify_product_tree(root)["errors"]):
                self.assertTrue(any("schema differs from canonical registry" in e for e in failures), failures)
            aps.write_json(path, original)
            invalid = load(root / "examples/invalid/codeword-legacy.json")
            aps.write_json(root / "examples/valid/codeword.json", invalid)
            for failures in (aps.validate_schema_surfaces(root), aps.verify_product_tree(root)["errors"]):
                self.assertTrue(any("examples/valid/codeword.json" in e for e in failures), failures)

    def test_every_vector_cites_existing_files(self):
        paths = set()
        for stream in VECTORS.glob("*.jsonl"):
            for line in stream.read_text(encoding="utf-8").splitlines():
                vector = json.loads(line)
                self.assertTrue(vector["source_paths"], vector["vector_id"])
                paths.update(vector["source_paths"])
        self.assertTrue(paths)
        for path in paths:
            self.assertTrue((ROOT / path).is_file(), path)

    def test_all_topology_source_paths_and_counts(self):
        records = [json.loads(line) for line in (VECTORS / "topology.jsonl").read_text().splitlines()]
        self.assertEqual(7, len(records))
        for depth, record in enumerate(records):
            self.assertEqual(["specs/algorithms/branching-semantics.pseudo.md"], record["source_paths"])
            out = record["expected_output"]
            self.assertEqual("R", out["nodes"][0]["path"])
            self.assertEqual((3 ** (depth + 1) - 1) // 2, len(out["nodes"]))
            self.assertEqual(3 ** depth, len(out["leaves"]))
        for invalid in (True, False, -1, 1.0, "1", None):
            with self.assertRaises(ValueError):
                aps.topology_result(invalid)

    def test_semantic_checker_rejects_wrong_source_and_wrong_mask(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            aps.build_conformance_corpus(root, aps.canonical_math_data())
            path = root / "conformance/2.0/vectors/topology.jsonl"
            path.write_text(path.read_text().replace("branching-semantics", "topology-expansion", 1))
            path = root / "conformance/2.0/vectors/codewords.jsonl"
            path.write_text(path.read_text().replace("100110001", "100110010", 1))
            errors = aps.validate_conformance_semantics(root)
            self.assertTrue(any("APS-VEC-TOPOLOGY-0" in e for e in errors))
            self.assertTrue(any("APS-VEC-CODEWORD-09" in e for e in errors))

    def test_every_translate_has_exactly_sixteen_two_step_paths(self):
        masks = [int(word["signature"], 2) for word in self.book["codewords"]]
        self.assertEqual(16, len(set(masks)))
        self.assertEqual({c: 16 for c in masks}, Counter(a ^ b for a in masks for b in masks))
        # A nonempty subset can fail T^2 = T. The singleton {305} translates
        # zero to 305 on the first application and back to zero on the second.
        self.assertIn(305, masks)
        self.assertNotEqual(0 ^ 305, 0 ^ 305 ^ 305)
        self.check("codeword-set", wrapper("APS-CODEWORD-SET-2.0",
                   {"version": "2.0", "codewords": [self.book["codewords"][9]]}), False)
