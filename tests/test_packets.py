"""Check the shape of checked-in v0.1 packets. No review or trust decisions."""

import json
import unittest
from copy import deepcopy
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = Path("schemas/ai-source-verification-v0.1.json")
EXAMPLE = Path("examples/verification-packet-v0.1.example.json")
VALID = Path("fixtures/valid/verification-packet-v0.1.valid.json")
INVALID = Path("fixtures/invalid/verification-packet-v0.1.invalid.json")


def unique_object(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate JSON key")
    return fields


def reject_constant(_token):
    raise ValueError("invalid JSON number")


def decode(text):
    return json.loads(
        text, object_pairs_hook=unique_object, parse_constant=reject_constant
    )


def load(path):
    try:
        return decode((ROOT / path).read_text(encoding="utf-8"))
    except ValueError as exc:
        raise ValueError(f"Invalid JSON in {path}") from exc


class PacketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = load(SCHEMA)
        if schema.get("$schema") != Draft202012Validator.META_SCHEMA["$id"]:
            raise ValueError("Expected the v0.1 schema to use Draft 2020-12")
        Draft202012Validator.check_schema(schema)
        # No remote schema retrieval, even if a future edit adds a reference.
        cls.validator = Draft202012Validator(schema, registry=Registry())
        cls.valid = load(VALID)

    def errors(self, packet):
        # Report locations and constraints without dumping claims into CI logs.
        return [(e.json_path, e.validator) for e in self.validator.iter_errors(packet)]

    def test_examples_and_valid_fixtures(self):
        paths = {EXAMPLE, VALID}
        for directory in (EXAMPLE.parent, VALID.parent):
            paths.update(
                p.relative_to(ROOT) for p in (ROOT / directory).rglob("*.json")
            )
        for path in sorted(paths):
            with self.subTest(path=path):
                self.assertEqual(self.errors(load(path)), [])

    def test_invalid_fixtures_are_well_formed_json_and_fail_schema_validation(self):
        for path in sorted((ROOT / INVALID.parent).rglob("*.json")):
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(self.errors(load(path.relative_to(ROOT))))

    def test_invalid_fixture_lacks_only_the_contract(self):
        packet = load(INVALID)
        self.assertNotIn("verificationContract", packet)
        self.assertEqual(self.errors(packet), [("$", "required")])
        packet["verificationContract"] = self.valid["verificationContract"]
        self.assertEqual(self.errors(packet), [])

    def test_required_packet_sections(self):
        for field in (
            "schemaVersion",
            "packetStatus",
            "verificationManifest",
            "authority",
            "verificationContract",
            "receiptRequirements",
        ):
            with self.subTest(field=field):
                packet = self.valid.copy()
                del packet[field]
                self.assertEqual(self.errors(packet), [("$", "required")])

    def test_version_and_status(self):
        for field, value, keyword in (
            ("schemaVersion", "unknown", "const"),
            ("packetStatus", "unknown", "enum"),
        ):
            with self.subTest(field=field):
                self.assertEqual(
                    self.errors(self.valid | {field: value}), [(f"$.{field}", keyword)]
                )

    def test_provenance_and_attestation(self):
        packet = deepcopy(self.valid)
        contract = packet["verificationContract"]
        contract["provenanceChain"][0]["step"] = True
        self.assertEqual(
            self.errors(packet),
            [("$.verificationContract.provenanceChain[0].step", "type")],
        )
        contract["provenanceChain"] = []
        self.assertEqual(
            self.errors(packet),
            [("$.verificationContract.provenanceChain", "minItems")],
        )
        contract["provenanceChain"] = self.valid["verificationContract"][
            "provenanceChain"
        ]
        contract["attestationSpec"]["claims"] = []
        self.assertEqual(
            self.errors(packet),
            [("$.verificationContract.attestationSpec.claims", "minItems")],
        )

    def test_authority_and_receipt_shape(self):
        packet = deepcopy(self.valid)
        packet["authority"]["unexpected"] = True
        self.assertEqual(self.errors(packet), [("$.authority", "additionalProperties")])
        del packet["authority"]["unexpected"]
        packet["receiptRequirements"]["requiredSignoff"] = "true"
        self.assertEqual(
            self.errors(packet), [("$.receiptRequirements.requiredSignoff", "type")]
        )

    def test_ambiguous_json_is_rejected_before_validation(self):
        for text in (
            '{"authority":{"basis":"a","basis":"b"}}',
            "NaN",
            "Infinity",
            "-Infinity",
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                decode(text)


if __name__ == "__main__":
    unittest.main()
