"""Recover a journaled publication only after verifying the remote merge."""
import argparse
import json
import re
from pathlib import Path
import kuz_git as k


def recover(apply=False):
    journal = Path(k.git("rev-parse", "--absolute-git-dir")) / "kuzcoin-publication.json"
    k.check(journal.is_file() and not journal.is_symlink(), "Missing or unsafe journal")
    data = json.loads(journal.read_bytes())
    base, tip = data["base"], data["tip"]
    k.check(all(re.fullmatch(r"[0-9a-f]{40}", v) for v in (base, tip)), "Invalid journal commits")
    k.check(k.git("branch", "--show-current") == "main" and not k.git("status", "--porcelain"), "Require clean main")
    valid = {k.URL, k.URL + ".git", f"git@github.com:{k.REPO}.git", f"git@github.com:{k.REPO}"}
    for options in ([], ["--push"]):
        k.check(k.git("remote", "get-url", *options, "--all", "origin") in valid, "Unexpected origin")
    k.check(k.api("user").get("login") == k.OWNER, "Unexpected GitHub identity")
    k.check(k.git("rev-parse", tip + "^") == base, "Invalid source lineage")
    k.check(k.git("diff", "--name-only", base, tip).splitlines() == data["paths"], "Unexpected paths")
    k.check(set(data["paths"]) == set(data["sha256"]), "Invalid journal paths")
    for path in data["paths"]:
        k.check(k.sha(k.committed(Path(path), ref=tip)) == data["sha256"][path], "Invalid publication digest")
    branch = "automation/publication-" + tip
    prs = json.loads(k.run("gh", "pr", "list", "--repo", k.REPO, "--head", branch,
                          "--base", "main", "--state", "all", "--json",
                          "number,state,headRefOid,mergeCommit,url"))
    k.check(len(prs) == 1 and prs[0]["headRefOid"] == tip, "Missing or ambiguous publication PR")
    pr = prs[0]
    print("PUBLICATION_PR=" + pr["url"])
    print("PR_STATE=" + pr["state"])
    k.check(pr["state"] == "MERGED", "Publication not merged; inspect CI and PR before retry")
    merged = pr["mergeCommit"]["oid"]
    k.git("fetch", "origin", "main")
    k.check(k.git("rev-parse", "origin/main") == merged, "Remote advanced; manual review required")
    k.check(k.git("rev-parse", merged + "^1") == base and k.git("rev-parse", merged + "^2") == tip, "Unexpected merge lineage")
    k.check(not k.git("diff", "--name-only", tip, merged), "Merged content differs")
    k.check(k.git("rev-parse", "HEAD") in (tip, merged), "Unexpected local HEAD")
    if not apply:
        print("RECOVERY=DRY_RUN")
        return
    k.git("merge", "--ff-only", "origin/main")
    k.check(k.ready() == merged, "Synchronization check failed")
    journal.unlink()
    print("RECOVERY=VERIFIED")
    print("SYNCED_COMMIT=" + merged)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    with k.lock():
        recover(args.apply)


if __name__ == "__main__":
    k.execute(main)
