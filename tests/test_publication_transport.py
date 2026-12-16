"""Offline tests of the real PR transport; no GitHub mutations."""
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import kuz_git as k


class PublicationTransport(unittest.TestCase):
    def exercise(self, states, wrong_parent=False):
        head, tip, merged = "a"*40, "b"*40, "c"*40
        url = k.URL + "/pull/123"
        calls = []

        def run(*args, **kwargs):
            calls.append(args)
            if args[:3] == ("gh", "pr", "create"):
                return url.encode()
            if args[:3] == ("gh", "pr", "checks") and "--json" in args:
                return json.dumps(states).encode()
            if args[:3] == ("gh", "pr", "view"):
                return json.dumps(dict(state="MERGED", headRefOid=tip,
                    baseRefName="main", mergeCommit=dict(oid=merged))).encode()
            return b""

        def git(*args):
            calls.append(args)
            if args == ("rev-parse", "origin/main"):
                return merged
            if args == ("rev-parse", merged + "^1"):
                return tip if wrong_parent else head
            if args == ("rev-parse", merged + "^2"):
                return tip
            return ""

        with patch.object(k, "run", side_effect=run), patch.object(k, "git", side_effect=git), patch.object(k, "ready", return_value=merged):
            try:
                result = k.merge_publication(head, tip)
            except ValueError as exc:
                result = str(exc)
        return result, calls

    def checks(self):
        return [dict(name=name, state="SUCCESS") for name in
                ("php", "offline-tests", "solidity")]

    def test_success(self):
        result, calls = self.exercise(self.checks())
        self.assertEqual(result, "c"*40)
        self.assertIn(("merge", "--ff-only", "origin/main"), calls)

    def test_missing_failed_skipped_or_duplicate_check(self):
        for states in (self.checks()[:-1],
                       [dict(name="php", state="FAILURE")] + self.checks()[1:],
                       [dict(name="php", state="SKIPPED")] + self.checks()[1:],
                       self.checks() + self.checks()[:1]):
            with self.subTest(states=states):
                result, calls = self.exercise(states)
                self.assertIn("Mandatory CI", result)
                self.assertFalse(any(c[:3] == ("gh", "pr", "merge") for c in calls))

    def test_wrong_merge_parent(self):
        result, calls = self.exercise(self.checks(), wrong_parent=True)
        self.assertIn("Unexpected merge lineage", result)
        self.assertNotIn(("merge", "--ff-only", "origin/main"), calls)
