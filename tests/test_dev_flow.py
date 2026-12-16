"""Use a disposable local remote. No GitHub, Foundry installation or wallet needed."""
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SOURCE / "tools"))
import dev_flow as d
import gogit_public as g
import gogit_network as n
import dev_flow_network as dn
import kuz_git as k


def sample_log():
    lines = [f"[PASS] {name} (gas: 1)" for name in sorted(g.TESTS)]
    lines.append("Ran 1 test suite in 2ms: 7 tests passed, 0 failed, 0 skipped (7 total tests)")
    return "\n".join(lines).encode()


class Flow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name).resolve()
        self.root = base / "working"
        self.root.mkdir()
        self.enterContext(patch.dict(os.environ, {"GIT_CONFIG_GLOBAL": os.devnull,
                                                  "GIT_CONFIG_NOSYSTEM": "1"}))
        self.enterContext(patch.object(k, "ROOT", self.root))
        self.out = self.enterContext(redirect_stdout(io.StringIO()))
        k.git("init", "--quiet", "-b", "main")
        k.git("config", "user.name", "Local Test")
        k.git("config", "user.email", "test@example.invalid")
        for path in (d.DRAFT, g.history(g.BASELINE), g.PRODUCER, n.PRODUCER,
                     Path("tools/kuz_git.py"), Path("tools/dev_flow.py"),
                     Path("tools/dev_flow_network.py")):
            (self.root / path).parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(SOURCE / path, self.root / path)
        shutil.copyfile(SOURCE / g.history(g.BASELINE), self.root / k.LATEST)
        self.commit_all("fixture")
        k.git("init", "--quiet", "--bare", "-b", "main", str(base / "remote.git"))
        k.git("remote", "add", "origin", str(base / "remote.git"))
        k.git("push", "-u", "origin", "main")
        git = k.git

        def local(*args):
            if args[:2] == ("remote", "get-url"):
                return k.URL + ".git"
            return git(*args)

        self.enterContext(patch.object(k, "git", local))
        self.enterContext(patch.object(k, "api", self.api))
        self.enterContext(patch.object(k, "merge_publication", self.local_publication))
        self.threads, self.comments, self.posts = [], [], []
        self.timeout = False

    def local_publication(self, head, tip):
        # Offline fixture only: emulate the transport without contacting GitHub.
        k.git("push", "origin", "HEAD:refs/heads/main")
        self.assertEqual(k.ready(), tip)
        return tip

    def commit_all(self, message):
        k.git("add", "--all")
        k.git("commit", "-q", "-m", message)

    def api(self, endpoint, payload=None):
        if endpoint == "user":
            return {"login": k.OWNER}
        self.assertEqual(endpoint, "graphql")
        query, args = payload["query"], payload["variables"]
        page = {"hasNextPage": False, "endCursor": None}
        if "discussionCategories" in query:
            return {"data": {"repository": {"id": "repo", "nameWithOwner": k.REPO,
                    "discussionCategories": {"nodes": [{"id": "cat", "name": d.CATEGORY}],
                                             "pageInfo": page}}}}
        if query in (d.DISCUSSIONS, d.COMMENTS):
            a, b, values = (("repository", "discussions", self.threads) if query == d.DISCUSSIONS
                            else ("node", "comments", self.comments))
            return {"data": {a: {b: {"nodes": values, "pageInfo": page}}}}
        self.assertIn(query, (d.CREATE, d.COMMENT))
        value = args["input"]
        self.posts.append(query)
        obj = {"id": str(len(self.posts)), "url": k.URL + "/discussions/7", "body": value["body"],
               "createdAt": "2026-12-16T00:00:00Z", "author": {"login": k.OWNER}}
        if query == d.CREATE:
            self.assertEqual(value["repositoryId"], "repo")
            obj.update(title=value["title"], category={"id": value["categoryId"]})
            self.threads.append(obj)
            result = {"createDiscussion": {"discussion": obj}}
        else:
            self.assertEqual(value["discussionId"], self.threads[0]["id"])
            obj["url"] += "#discussioncomment-9"
            self.comments.append(obj)
            result = {"addDiscussionComment": {"comment": obj}}
        if self.timeout:
            raise TimeoutError
        return {"data": result}

    def publish_build(self):
        head = k.ready()
        step = g.PREFIX + "001"
        metrics = dict(g.test_counts(sample_log()), build_pass=1, format_pass=1)
        data = k.encode(g.result(step, head, metrics))
        k.publish_files(head, {k.LATEST: data, g.history(step): data}, "build report")

    def publish_network(self):
        head = k.ready()
        step = n.PREFIX + "001"
        data = k.encode(n.result(step, head, {"cast_present": 1, "rpc_pass": 1,
                                              "chain_id": n.CHAIN_ID}))
        k.publish_files(head, {k.LATEST: data, n.history(step): data}, "network report")

    def test_step_two_final_only_round_trip(self):
        self.publish_network()
        dn.process(False)
        self.assertFalse(self.posts)
        dn.process(True)
        dn.process(True)
        self.assertEqual(self.posts, [d.CREATE])
        self.assertFalse(self.comments)
        self.assertEqual(self.threads[0]["title"], dn.TITLE)
        self.assertIn("wallets", self.threads[0]["body"])
        self.assertIn("KUZCOIN-02-FHC2-NETWORK-001.json", self.threads[0]["body"])
        self.assertEqual(json.loads(k.committed(dn.RECEIPT))["request_sha256"],
                         k.sha(k.committed(dn.REQUEST)))
        self.assertEqual(k.ready(), k.git("rev-parse", "origin/main"))

    def test_step_two_final_rejects_step_one_report(self):
        with self.assertRaisesRegex(ValueError, "Invalid STEP-02 report identifier"):
            dn.process(True)
        self.assertFalse(self.posts)

    def test_step_two_unknown_post_blocks_duplicate(self):
        self.publish_network()
        graphql = d.graphql

        def fail_create(query, **variables):
            if query == d.CREATE:
                raise TimeoutError
            return graphql(query, **variables)

        with patch.object(dn.d, "graphql", side_effect=fail_create), self.assertRaises(TimeoutError):
            dn.process(True)
        with self.assertRaisesRegex(ValueError, "Uncertain STEP-02 FINAL publication"):
            dn.process(True)
        self.assertFalse(self.posts)

    def test_round_trip_and_duplicate_commands(self):
        d.process(d.START, True)
        d.process(d.START, True)
        self.publish_build()
        d.process(d.FINAL, True)
        d.process(d.FINAL, True)
        self.assertEqual(self.posts, [d.CREATE, d.COMMENT])
        for command in [d.START, d.FINAL]:
            req, rec = d.paths(command)
            receipt = json.loads(k.committed(rec))
            self.assertEqual(receipt["request_sha256"], k.sha(k.committed(req)))
            self.assertEqual(receipt["status"], "PUBLISHED")
        self.assertEqual(k.ready(), k.git("rev-parse", "origin/main"))
        self.assertEqual(len(list((self.root / ".git/kuzcoin-backups").glob("*.bundle"))), 5)

    def test_read_only_default(self):
        head = k.ready()
        self.assertEqual(g.read_report()["step_status"], "REVIEW")
        d.process(d.START, False)
        self.assertEqual(k.ready(), head)
        self.assertFalse(self.posts)

    def test_no_start(self):
        with self.assertRaisesRegex(ValueError, "No verified START"):
            d.process(d.FINAL, True)
        self.assertFalse(self.posts)

    def test_remote_ci_cannot_close_a_local_step(self):
        d.process(d.START, True)
        with self.assertRaisesRegex(ValueError, "Preflight"):
            d.process(d.FINAL, True)
        self.assertFalse(self.comments)

    def test_interruption_after_start_or_final(self):
        for command in (d.START, d.FINAL):
            if command == d.FINAL:
                self.publish_build()
            self.timeout = True
            with self.assertRaises(TimeoutError):
                d.process(command, True)
            self.timeout = False
            d.process(command, True)
            self.assertEqual(self.posts.count(d.CREATE if command == d.START else d.COMMENT), 1)
            self.assertTrue((self.root / d.paths(command)[1]).is_file())

    def test_unknown_outcome_blocks_retry(self):
        with patch.object(d, "send", side_effect=TimeoutError), self.assertRaises(TimeoutError):
            d.process(d.START, True)
        with self.assertRaisesRegex(ValueError, "Uncertain"):
            d.process(d.START, True)
        self.assertFalse(self.posts)

    def test_tampered_receipt(self):
        d.process(d.START, True)
        self.publish_build()
        (self.root / d.paths(d.START)[1]).write_text("{}")
        self.commit_all("change receipt")
        k.git("push")
        with self.assertRaisesRegex(ValueError, "START receipt"):
            d.process(d.FINAL, True)
        self.assertFalse(self.comments)

    def test_changed_author(self):
        d.process(d.START, True)
        self.threads[0]["author"]["login"] = "stranger"
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            d.process(d.START, True)

    def test_no_extra_fields_or_stale_reports(self):
        self.publish_build()
        clean = g.read_report(final=True)
        changed = dict(clean, debug="not for publication")
        for rel in (g.history(clean["step_id"]), k.LATEST):
            (self.root / rel).write_bytes(k.encode(changed))
        self.commit_all("additional data")
        with self.assertRaisesRegex(ValueError, "Noncanonical"):
            g.read_report(final=True)

    def test_backup_failure(self):
        with patch.object(k, "backup", side_effect=OSError), self.assertRaises(OSError):
            d.process(d.START, True)
        self.assertFalse(self.posts)
        self.assertFalse((self.root / d.paths(d.START)[0]).exists())

    def test_invalid_forge_log(self):
        for data in [b"", sample_log().replace(b"0 skipped", b"1 skipped"),
                     sample_log().replace(b"testMetadata()", b"testNew()")]:
            with self.assertRaises(ValueError):
                g.test_counts(data)

    def test_pagination(self):
        page1 = {"nodes": [1], "pageInfo": {"hasNextPage": True, "endCursor": "A"}}
        page2 = {"nodes": [2], "pageInfo": {"hasNextPage": False}}
        with patch.object(d, "graphql", side_effect=[{"repo": {"items": p}}
                                                    for p in (page1, page2)]):
            self.assertEqual(list(d.pages("", "repo", "items")), [1, 2])

    def test_dirty_tree(self):
        (self.root / "unknown").touch()
        with self.assertRaisesRegex(ValueError, "clean"):
            d.process(d.START, True)
        self.assertFalse(self.posts)

    def test_incomplete_or_extra_metrics_blocked(self):
        metrics = dict(g.test_counts(sample_log()), build_pass=1, format_pass=1)
        for extra in ({"build_pass": 0}, {"tests_passed": 5}, {"private": "do not send"}):
            with self.assertRaises(ValueError):
                g.result(g.PREFIX + "001", k.ready(), dict(metrics, **extra))

    def test_edited_contract_invalidates_report(self):
        self.publish_build()
        (self.root / "src").mkdir()
        (self.root / "src/KuzCoin.sol").write_text("// changed")
        self.commit_all("contract changed")
        with self.assertRaisesRegex(ValueError, "Code changed"):
            g.read_report(final=True)

    def test_step_one_report_survives_unrelated_flow_update(self):
        self.publish_build()
        (self.root / "tools/dev_flow.py").write_text("# changed flow\n")
        (self.root / "tools/gogit_public.py").write_text("# changed producer\n")
        self.commit_all("update the flow")
        k.git("push")
        self.assertEqual(g.read_report(final=True)["step_status"], "PASS")

    def test_gogit_never_publishes(self):
        with patch.object(sys, "argv", ["dev_flow.py", "GOGIT", "--publish"]):
            with self.assertRaisesRegex(ValueError, "read-only"):
                d.main()
        self.assertFalse(self.posts)

    def test_network_report_round_trip_and_gogit(self):
        original_run = k.run

        def fake_run(*args, **kwargs):
            if args[:2] == ("cast", "--version"):
                return b"cast test-version\n"
            if args[:2] == ("cast", "chain-id"):
                return b"84532\n"
            return original_run(*args, **kwargs)

        with patch.object(n.socket, "gethostname", return_value="fhc2"), \
             patch.object(n.os, "geteuid", return_value=0), \
             patch.object(n.shutil, "which", return_value="/fake/cast"), \
             patch.object(k, "run", side_effect=fake_run), \
             patch.object(k, "test_flow"):
            with patch.object(sys, "argv", ["gogit_network.py"]):
                n.main()
            self.assertFalse((self.root / n.history(n.PREFIX + "001")).exists())
            with patch.object(sys, "argv", ["gogit_network.py", "--publish"]):
                n.main()
        self.assertEqual(n.read_report()["metrics"]["chain_id"], 84532)
        self.assertEqual(json.loads(k.committed(k.LATEST))["step"], n.STEP)
        self.assertEqual(len(list((self.root / ".git/kuzcoin-backups").glob("*.bundle"))), 1)
        self.assertNotIn("test-version", k.committed(k.LATEST).decode())
        self.assertNotIn("test-version", self.out.getvalue())
        with patch.object(sys, "argv", ["dev_flow.py", "GOGIT"]):
            d.main()
        self.assertIn('"step": "STEP-02"', self.out.getvalue())

    def test_network_rejects_wrong_chain_without_publication(self):
        original_run = k.run

        def fake_run(*args, **kwargs):
            if args[:2] == ("cast", "--version"):
                return b"cast test-version\n"
            if args[:2] == ("cast", "chain-id"):
                return b"1\n"
            return original_run(*args, **kwargs)

        with patch.object(n.socket, "gethostname", return_value="fhc2"), \
             patch.object(n.os, "geteuid", return_value=0), \
             patch.object(n.shutil, "which", return_value="/fake/cast"), \
             patch.object(k, "run", side_effect=fake_run), \
             patch.object(k, "test_flow"), \
             patch.object(sys, "argv", ["gogit_network.py", "--publish"]):
            with self.assertRaisesRegex(ValueError, "chain ID"):
                n.main()
        self.assertEqual(json.loads(k.committed(k.LATEST))["step"], k.STEP)
