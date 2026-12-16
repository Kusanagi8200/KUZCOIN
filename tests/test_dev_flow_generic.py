import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import dev_flow_generic as g

class GenericFlowTests(unittest.TestCase):
    def test_valid_step(self):
        self.assertEqual(g.validate_step("STEP-03"), "STEP-03")

    def test_invalid_steps(self):
        for step in ("STEP-01", "STEP-02", "../secret", "STEP-003"):
            with self.assertRaises(ValueError):
                g.validate_step(step)

    def test_paths(self):
        req, rec = g.paths("STEP-03", g.d.START)
        self.assertEqual(req.name, "STEP-03-start.json")
        self.assertEqual(rec.name, req.name)
        self.assertNotEqual(req.parent, rec.parent)

    def test_invalid_command(self):
        with self.assertRaises(ValueError):
            g.paths("STEP-03", "UNKNOWN")

    def test_unregistered_final(self):
        with self.assertRaises(ValueError):
            g.final_evidence("STEP-07")

    def test_step03_registered(self):
        self.assertIs(g.VALIDATORS["STEP-03"], g.wallet_final)

    def test_step03_evidence(self):
        with patch.object(g.k, "git", return_value="1"):
            report, rel = g.wallet_final()
            self.assertTrue(report["funding_sufficient"])
            self.assertEqual(rel.name, "step03-cost-estimate-001.json")

    def test_step03_rejects_changed_history(self):
        with patch.object(g.k, "git", return_value="2"):
            with self.assertRaises(ValueError):
                g.wallet_final()

    def test_transition_order(self):
        with patch.object(g.k, "ready"), patch.object(g, "opening"), \
             patch.object(g, "process") as process, patch.object(g.k, "safe_path") as path:
            path.return_value.is_file.return_value = True
            g.transition("STEP-03", True)
            self.assertEqual([c.args for c in process.call_args_list],
                             [("STEP-03", g.d.FINAL, True), ("STEP-04", g.d.START, True)])

    def test_transition_blocks_missing_final(self):
        with patch.object(g.k, "ready"), patch.object(g, "opening"), \
             patch.object(g, "process") as process, patch.object(g.k, "safe_path") as path:
            path.return_value.is_file.return_value = False
            with self.assertRaises(ValueError):
                g.transition("STEP-03", True)
            process.assert_called_once_with("STEP-03", g.d.FINAL, True)

    def test_transition_preview(self):
        with patch.object(g.k, "ready"), patch.object(g, "opening"), \
             patch.object(g, "process") as process:
            g.transition("STEP-03")
            process.assert_called_once_with("STEP-03", g.d.FINAL, False)

    def test_unknown_transition(self):
        with self.assertRaises(ValueError):
            g.transition("STEP-07", True)

    def test_step04_simulation_evidence(self):
        report, rel = g.simulation_final()
        self.assertFalse(report["broadcast"])
        self.assertEqual(rel.name, "step04-simulation-001.json")

    def test_step04_transition_registered(self):
        self.assertEqual(g.TRANSITIONS["STEP-04"], "STEP-05")

    def test_step05_deployment_evidence(self):
        report, rel = g.deployment_final()
        self.assertEqual(report["transaction_status"], "SUCCESS")
        self.assertEqual(rel.name, "step05-deployment-001.json")

    def test_step05_rejects_failed_receipt(self):
        import json
        original = g.k.committed
        def altered(path):
            raw = original(path)
            if str(path).endswith("step05-deployment-001.json"):
                report = json.loads(raw)
                report["transaction_status"] = "FAILED"
                return g.k.encode(report)
            return raw
        with patch.object(g.k, "committed", side_effect=altered):
            with self.assertRaises(ValueError):
                g.deployment_final()

    def test_step05_transition_registered(self):
        self.assertEqual(g.TRANSITIONS["STEP-05"], "STEP-06")

    def test_request_deterministic(self):
        first = g.request("STEP-03", g.d.START, "body")
        self.assertEqual(first, g.request("STEP-03", g.d.START, "body"))
        self.assertNotEqual(first, g.request("STEP-03", g.d.START, "other"))

    def test_start_draft(self):
        with patch.object(g.k, "committed",
                          return_value=b"# KUZCOIN | STEP-03 - Start\nBody"):
            title, body = g.opening("STEP-03")
            self.assertEqual(body, "Body")
            self.assertTrue(title.startswith("KUZCOIN"))

    def test_resume_reserved_start(self):
        from unittest.mock import MagicMock
        item = {"id": "discussion", "url": "https://github.com/Kusanagi8200/KUZCOIN/discussions/99"}
        req, rec = g.paths("STEP-07", g.d.START)
        data = g.request("STEP-07", g.d.START, "Body")
        def path(rel):
            result = MagicMock()
            result.exists.return_value = rel == req
            return result
        with patch.object(g.k, "ready", return_value="head"), \
             patch.object(g, "opening", return_value=("Title", "Body")), \
             patch.object(g.d, "category", return_value=("repo", "cat")), \
             patch.object(g, "find_start", side_effect=[None, None, None, item]), \
             patch.object(g.k, "safe_path", side_effect=path), \
             patch.object(g.k, "committed", side_effect=lambda rel: data if rel == req else b"receipt"), \
             patch.object(g.k, "git", return_value="1"), \
             patch.object(g.d, "send", return_value=item) as send, \
             patch.object(g, "receipt", return_value=b"receipt"), \
             patch.object(g.k, "publish_files") as publish:
            g.process("STEP-07", g.d.START, True, resume=True)
            send.assert_called_once()
            publish.assert_called_once_with("head", {rec: b"receipt"},
                                            "dev-flow: verify STEP-07 START-DEV-FLOW")

if __name__ == "__main__":
    unittest.main()
