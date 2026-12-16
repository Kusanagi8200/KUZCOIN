"""GitHub and Git checks shared by the KUZCOIN command-line tools."""
import fcntl
import hashlib
import json
import os
import subprocess
import sys
import re
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]
OWNER = "Kusanagi8200"
REPO = f"{OWNER}/KUZCOIN"
URL = f"https://github.com/{REPO}"
REPORTS = Path("reports/assistant-results")
LATEST = REPORTS / "latest.json"
STEP = "STEP-01"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode()


def now():
    return datetime.now(timezone.utc).isoformat()


def run(*args, data=None, timeout=90):
    # Never relay arbitrary tool output or command arguments to a public report.
    result = subprocess.run(args, cwd=ROOT, input=data, capture_output=True,
                            timeout=timeout, env={**os.environ, "GIT_TERMINAL_PROMPT": "0",
                                                 "GIT_OPTIONAL_LOCKS": "0", "GH_PROMPT_DISABLED": "1"})
    check(result.returncode == 0, f"{Path(args[0]).name} failed, code {result.returncode}")
    return result.stdout


def git(*args):
    return run("git", *args).decode().strip()


def api(endpoint, payload=None):
    args = ["gh", "api", "--hostname", "github.com", endpoint]
    if payload is not None:
        args += ["--input", "-"]
    result = json.loads(run(*args, data=encode(payload) if payload is not None else None))
    check(isinstance(result, dict) and not result.get("errors"), "GitHub API rejected the request")
    return result


def safe_path(relative):
    path = ROOT / relative
    check(path.is_relative_to(ROOT) and path.resolve() == path and not path.is_symlink(),
          "Unexpected path or symlink")
    return path


def committed(relative, ref="HEAD"):
    data = run("git", "show", f"{ref}:{relative}")
    if ref == "HEAD":
        check(safe_path(relative).read_bytes() == data, "Local source differs from HEAD")
    return data


def ready():
    check(git("rev-parse", "--show-toplevel") == str(ROOT), "Wrong working directory")
    check(git("branch", "--show-current") == "main", "Use main")
    check(not git("status", "--porcelain"), "Working tree must be clean")
    valid = {URL, URL + ".git", f"git@github.com:{REPO}.git", f"git@github.com:{REPO}"}
    for options in ([], ["--push"]):
        check(git("remote", "get-url", *options, "--all", "origin") in valid, "Unexpected origin")
    head = git("rev-parse", "HEAD")
    check(head == git("rev-parse", "origin/main"), "Tracking branch differs")
    check(git("ls-remote", "origin", "refs/heads/main").split() == [head, "refs/heads/main"],
          "Remote main differs")
    check(api("user").get("login") == OWNER, "Unexpected GitHub identity")
    return head


def test_flow():
    check(safe_path("tests/test_dev_flow.py").is_file(), "Missing publication tests")
    run(sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", timeout=180)
    print("DEV_FLOW_TESTS=PASS")


@contextmanager
def lock():
    # A lock on the Git directory releases automatically on process exit.
    fd = os.open(git("rev-parse", "--absolute-git-dir"), os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(fd)


def backup(head):
    folder = Path(git("rev-parse", "--absolute-git-dir")) / "kuzcoin-backups"
    check(not folder.is_symlink(), "Unsafe backup location")
    folder.mkdir(mode=0o700, exist_ok=True)
    bundle = folder / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + ".bundle")
    check(not bundle.exists() and not bundle.is_symlink(), "Backup already exists")
    git("bundle", "create", str(bundle), "--all")
    git("bundle", "verify", str(bundle))
    check(git("bundle", "list-heads", str(bundle), "refs/heads/main").split()
          == [head, "refs/heads/main"], "Backup is missing main")
    digest = sha(bundle.read_bytes())
    sidecar = bundle.with_suffix(".bundle.sha256")
    with sidecar.open("x") as out:
        out.write(f"{digest}  {bundle.name}\n")
    check(sha(bundle.read_bytes()) == sidecar.read_text().split()[0], "Backup checksum failed")
    print("BACKUP_SHA256=" + digest)


def verify_publication_ci(tip, waiting=False):
    """Use REST rather than gh pr checks --json (absent in gh 2.45)."""
    pending = False
    for workflow, name in ((456585990, "php"), (456393057, "offline-tests"),
                           (437734243, "solidity")):
        result = api(f"repos/{REPO}/actions/workflows/{workflow}/runs"
                     f"?head_sha={tip}&event=pull_request&per_page=100")
        runs = result["workflow_runs"]
        if waiting and result["total_count"] == len(runs) == 0:
            pending = True
            continue
        check(result["total_count"] == len(runs) == 1,
              "Mandatory CI missing or ambiguous: " + name)
        item = runs[0]
        check(item["head_sha"] == tip and item["event"] == "pull_request",
              "Mandatory CI identity mismatch: " + name)
        if waiting and item["status"] in ("queued", "in_progress", "requested", "waiting", "pending"):
            pending = True
            continue
        check(item["status"] == "completed" and item["conclusion"] == "success",
              "Mandatory CI unsuccessful: " + name)
        jobs = api(f"repos/{REPO}/actions/runs/{item['id']}/jobs?per_page=100")
        matches = [job for job in jobs["jobs"] if job["name"] == name]
        check(jobs["total_count"] == len(jobs["jobs"]) and len(matches) == 1
              and matches[0]["status"] == "completed"
              and matches[0]["conclusion"] == "success",
              "Mandatory CI job unsuccessful: " + name)

    return not pending


def wait_publication_ci(tip):
    deadline = time.monotonic() + 900
    while True:
        if verify_publication_ci(tip, waiting=True):
            verify_publication_ci(tip)
            return
        check(time.monotonic() < deadline, "Mandatory CI timeout; recover existing PR")
        time.sleep(10)


def merge_publication(head, tip):
    """Publish a reviewed commit through a PR, never directly to main."""
    branch = "automation/publication-" + tip
    git("push", "origin", f"{tip}:refs/heads/{branch}")
    url = run("gh", "pr", "create", "--repo", REPO, "--base", "main",
              "--head", branch, "--title", "KUZCOIN automated publication",
              "--body", "Validated GOGIT or DEV-FLOW publication.").decode().strip()
    check(re.fullmatch(re.escape(URL) + r"/pull/[1-9][0-9]*", url),
          "Unexpected PR URL")
    print("PUBLICATION_PR=" + url, flush=True)
    # Do not request auto-merge before checks: while protection is disabled,
    # GitHub could merge immediately. Explicitly verify all three jobs first.
    wait_publication_ci(tip)
    pr = api(f"repos/{REPO}/pulls/{url.rsplit('/', 1)[1]}")
    check(pr["head"]["sha"] == tip and pr["base"]["sha"] == head
          and pr["base"]["ref"] == "main" and pr["state"] == "open",
          "Publication PR changed before merge")
    check(git("ls-remote", "origin", "refs/heads/main").split()
          == [head, "refs/heads/main"], "Remote main changed before merge")
    run("gh", "pr", "merge", url, "--repo", REPO, "--auto", "--merge",
        "--match-head-commit", tip)
    # Checks can finish before GitHub records the merge.
    for _ in range(60):
        pr = json.loads(run("gh", "pr", "view", url, "--repo", REPO,
                            "--json", "state,headRefOid,mergeCommit,baseRefName"))
        check(pr["headRefOid"] == tip and pr["baseRefName"] == "main",
              "Publication PR changed")
        check(pr["state"] != "CLOSED", "Publication PR closed without merge")
        if pr["state"] == "MERGED":
            merged = pr["mergeCommit"]["oid"]
            git("fetch", "origin", "main")
            check(git("rev-parse", "origin/main") == merged,
                  "Remote advanced after publication; inspect before continuing")
            check(git("rev-parse", merged + "^1") == head
                  and git("rev-parse", merged + "^2") == tip,
                  "Unexpected merge lineage")
            check(not git("diff", "--name-only", tip, merged),
                  "Merged content differs")
            git("merge", "--ff-only", "origin/main")
            check(ready() == merged, "Synchronization check failed")
            return merged
        time.sleep(5)
    raise ValueError("Publication merge pending; inspect PR before retry")


def publish_files(head, files, message):
    """Only store explicitly selected paths. Never reset, force or retry on failure."""
    check(ready() == head, "Base changed")
    check(not (Path(git("rev-parse", "--absolute-git-dir")) / "kuzcoin-publication.json").exists(),
          "Pending publication journal; inspect before retry")
    for rel in files:
        dest = safe_path(rel)
        if dest.exists():
            check(rel == LATEST, "Immutable file already exists")
            committed(rel)
    backup(head)
    for rel, data in files.items():
        dest = safe_path(rel)
        dest.parent.mkdir(parents=True, exist_ok=True)
        if rel == LATEST:
            with NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
                tmp.write(data)
            os.replace(tmp.name, dest)
        else:
            with dest.open("xb") as out:
                out.write(data)
        check(dest.read_bytes() == data, "Write verification failed")
    paths = sorted(map(str, files))
    git("add", "--", *paths)
    check(git("diff", "--cached", "--name-only").splitlines() == paths, "Unexpected index")
    git("diff", "--cached", "--check")
    for path, data in files.items():
        check(run("git", "show", f":{path}") == data, "Unexpected staged data")
    git("commit", "-m", message, "--", *paths)
    tip = git("rev-parse", "HEAD")
    check(git("rev-parse", "HEAD^") == head and not git("status", "--porcelain")
          and git("diff", "--name-only", head, tip).splitlines() == paths, "Commit differs")
    for path, data in files.items():
        check(committed(path) == data, "Committed data differs")
    journal = Path(git("rev-parse", "--absolute-git-dir")) / "kuzcoin-publication.json"
    with journal.open("xb") as out:
        out.write(encode({"base": head, "tip": tip, "paths": paths,
                          "sha256": {str(p): sha(v) for p, v in files.items()}}))
        out.flush()
        os.fsync(out.fileno())
    merged = merge_publication(head, tip)
    journal.unlink()
    print("SYNCED_COMMIT=" + merged)
    return merged


def execute(action):
    print("##### SECTION RESULTS FOR ASSISTANT ######")
    try:
        action()
    except (OSError, KeyError, TypeError, IndexError, UnicodeError, json.JSONDecodeError,
            subprocess.SubprocessError) as exc:
        print("STATUS=BLOCKED\nERROR=" + type(exc).__name__)
        raise SystemExit(1) from None
    except ValueError as exc:
        print("STATUS=BLOCKED\nERROR=" + str(exc))
        raise SystemExit(1) from None
