"""Read-only comparison of the supplied rc.3 archive and this local working copy."""

import csv
import hashlib
import json
from pathlib import Path
import sys
import zipfile


def compare(original_archive: Path):
    here = Path(__file__).resolve().parents[3]
    with (here / "tools/product/tests/reference/ash-model-codewords.csv").open(newline="") as handle:
        expected = [r["codeword"] for r in csv.DictReader(handle)]
    with zipfile.ZipFile(original_archive) as archive:
        def prior(path):
            return archive.read("ASH-Pattern-System-main/" + path)
        if prior("VERSION").strip() != b"1.0.0-rc.3":
            raise ValueError("comparison requires the supplied APS 1.0.0-rc.3 snapshot")
        print("Original archive SHA-256", hashlib.sha256(original_archive.read_bytes()).hexdigest())
        original = [r["signature"] for r in json.loads(prior("canonical-data/1.0/codewords.json"))["codewords"]]
        corrected = [r["signature"] for r in json.loads((here / "canonical-data/2.0/codewords.json").read_bytes())["codewords"]]
        if corrected != expected or [w[:7] + w[8] + w[7] for w in original] != expected:
            raise ValueError("unexpected codebook or coordinate order")
        print("Changed masks by rank (1.0, 2.0)", [(i, a, b) for i, (a, b) in enumerate(zip(original, corrected)) if a != b])
        old = json.loads(prior("canonical-data/1.0/realms.json"))["realms"]
        new = json.loads((here / "canonical-data/2.0/realms.json").read_bytes())["realms"]
        if len(old) != 512 or [r["state_signature"] for r in old] != [r["state_signature"] for r in new]:
            raise ValueError("realm order mismatch")
        orbits = sum(a["orbit_id"] != b["orbit_id"] for a, b in zip(old, new))
        print("Changed orbit IDs at fixed input", orbits, "of 512")
        old_rows = prior("conformance/1.0/vectors/transformations.jsonl").splitlines()
        new_rows = (here / "conformance/2.0/vectors/transformations.jsonl").read_bytes().splitlines()
        changed = failures = 0
        for i, (old_row, new_row) in enumerate(zip(old_rows, new_rows, strict=True)):
            x, rank = divmod(i, 16)
            a, b = json.loads(old_row), json.loads(new_row)
            if a["source_signature"] != b["source_signature"] or b["source_signature"] != f"{x:09b}":
                raise ValueError(f"input mismatch at row {i}")
            if a["codeword_id"] != b["codeword_id"] or b["codeword_id"] != f"APS-CW-{rank:02d}":
                raise ValueError(f"mask ordering mismatch at row {i}")
            changed += a["target_signature"] != b["target_signature"]
            failures += int(b["target_signature"], 2) != x ^ int(expected[rank], 2)
        print("Changed transformation targets", changed, "of", len(new_rows))
        print("Corrected XOR differences versus ASH-Model", failures)
        if (orbits, changed, len(new_rows), failures) != (256, 4096, 8192, 0):
            raise ValueError("unexpected migration count")


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
