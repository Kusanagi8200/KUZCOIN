import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import gogit_contract as c
import dev_flow_generic as g


class ContractEvidence(unittest.TestCase):
    def fixture(self):
        dep = c.expected()
        return dict(schema_version=2, project="KUZCOIN", step="STEP-06",
            step_id="KUZCOIN-06-CONTRACT-001", step_status="PASS",
            next_action="STEP_06_FINAL_REVIEW", source_commit="a"*40,
            producer=str(c.PRODUCER), producer_sha256=c.k.sha(b"producer"),
            chain_id=84532, contract_address=dep["contract_address"],
            transaction_hash=dep["transaction_hash"], treasury_address=dep["treasury_address"],
            name="KUZAI Coin", symbol="KUZ", decimals=18,
            total_supply_raw=c.SUPPLY, treasury_balance_raw=c.SUPPLY,
            runtime_match=True, receipt_status="SUCCESS",
            explorer_source_verification="NOT_CHECKED", broadcast=False,
            block_number=123, runtime_sha256="b"*64)

    def test_schema(self):
        report = self.fixture()
        dep = c.expected()
        with patch.object(c, "expected", return_value=dep), patch.object(c.k, "committed", return_value=b"producer"):
            self.assertEqual(c.validate(report), report)
            for key, value in (("broadcast", True), ("runtime_match", False),
                               ("chain_id", 1), ("treasury_balance_raw", 0),
                               ("receipt_status", "FAILED"), ("decimals", 6),
                               ("secret", "unexpected")):
                with self.subTest(key=key), self.assertRaises(ValueError):
                    c.validate(dict(report, **{key: value}))

    def test_transition(self):
        self.assertEqual(g.TRANSITIONS["STEP-06"], "STEP-07")
        self.assertIs(g.VALIDATORS["STEP-06"], g.contract_final)
