"""Recovery integration test using a disposable local Git remote."""
import json
from pathlib import Path
from unittest.mock import patch
from test_dev_flow import Flow
import kuz_git as k
import recover_publication as recovery


class Recovery(Flow):
    def test_recover_merged_publication(self):
        base = k.ready()
        rel = Path("reports/recovery-fixture.json")
        data = b"{}\n"
        (self.root / rel).write_bytes(data)
        self.commit_all("publication fixture")
        tip = k.git("rev-parse", "HEAD")
        journal = self.root / ".git/kuzcoin-publication.json"
        journal.write_bytes(k.encode(dict(base=base, tip=tip, paths=[str(rel)],
                                         sha256={str(rel): k.sha(data)})))
        k.git("branch", "publication", tip)
        k.git("checkout", "--detach", base)
        k.git("merge", "--no-ff", "publication", "-m", "Merge fixture")
        merged = k.git("rev-parse", "HEAD")
        k.git("push", "origin", "HEAD:refs/heads/main")
        k.git("checkout", "main")
        original = k.run

        def run(*args, **kwargs):
            if args[:3] == ("gh", "pr", "list"):
                return json.dumps([dict(state="MERGED", headRefOid=tip,
                    mergeCommit=dict(oid=merged), url=k.URL + "/pull/123")]).encode()
            return original(*args, **kwargs)

        with patch.object(k, "run", side_effect=run):
            recovery.recover()
            self.assertTrue(journal.exists())
            self.assertEqual(k.git("rev-parse", "HEAD"), tip)
            recovery.recover(True)
        self.assertFalse(journal.exists())
        self.assertEqual(k.ready(), merged)
        self.assertEqual(k.committed(rel), data)
