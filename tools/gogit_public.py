"""Produce a fixed-field STEP-01 report. GOGIT in chat only reads existing results."""
import argparse
import json
import os
import re
import shutil
import socket
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import kuz_git as k

PRODUCER = Path("tools/gogit_public.py")
PREFIX = "KUZCOIN-01-FHC2-BUILD-"
ID = re.compile(PREFIX + r"[0-9]{3,6}")
BASELINE = "KUZCOIN-01-FHC2-PREFLIGHT-001"
BASELINE_SHA = "eec57f874aa56d4c27ed3d77c6edf15d07ade0fd414fafb7acf864b6d690ac6a"
TESTS = {
    "testMetadata()", "testInitialSupplyIsHeldByTreasury()", "testTreasuryCannotBeZero()",
    "testFreeTransferBetweenWallets()", "testInsufficientBalanceReverts()",
    "testTransferFromWithApproval()", "testFuzzTreasuryTransferPreservesSupply(uint96)",
}


def history(step_id):
    k.check(step_id == BASELINE or ID.fullmatch(step_id), "Invalid report identifier")
    return k.REPORTS / "history" / (step_id + ".json")


def test_counts(log):
    # Parse only the known test identifiers and summary. Never persist raw output.
    lines = log.decode().splitlines()
    names = [m[1] for line in lines if (m := re.match(r"^\[PASS\] (test\S+\)) ", line))]
    counts = [m.groups() for line in lines if (m := re.fullmatch(
        r"Ran .+?: (\d+) tests? passed, (\d+) failed, (\d+) skipped \((\d+) total tests?\)", line))]
    k.check(len(names) == len(TESTS) and set(names) == TESTS
            and counts == [(str(len(TESTS)), "0", "0", str(len(TESTS)))],
            "Unexpected or incomplete Forge test suite")
    return {"tests_passed": len(names), "tests_failed": 0, "tests_skipped": 0}


def result(step_id, commit, metrics):
    k.check(ID.fullmatch(step_id) and re.fullmatch("[0-9a-f]{40}", commit), "Invalid report source")
    expected = {"build_pass": 1, "format_pass": 1, "tests_passed": len(TESTS),
                "tests_failed": 0, "tests_skipped": 0}
    k.check(metrics == expected and all(type(v) is int for v in metrics.values()),
            "Local acceptance checks incomplete")
    return {"schema_version": 1, "project": "KUZCOIN", "step": k.STEP,
            "step_id": step_id, "step_status": "PASS", "next_action": "REVIEW_STEP_01",
            "source_commit": commit, "provenance": "FHC2_LOCAL_FOUNDRY",
            "producer": str(PRODUCER), "producer_sha256": k.sha(k.committed(PRODUCER, ref=commit)),
            "metrics": metrics}


def read_report(final=False):
    data = k.committed(k.LATEST)
    report = json.loads(data)
    step_id = report["step_id"]
    k.check(k.committed(history(step_id)) == data, "History differs from latest")
    if step_id == BASELINE:
        k.check(not final and k.sha(data) == BASELINE_SHA, "Preflight cannot close STEP-01")
    else:
        source = report["source_commit"]
        k.check(k.encode(result(step_id, source, report["metrics"])) == data,
                "Noncanonical or unverified report")
        origin = k.git("log", "-1", "--format=%H", "--", str(history(step_id)))
        k.check(k.git("rev-parse", origin + "^") == source, "Invalid report lineage")
        k.check(k.git("rev-list", "--count", "HEAD", "--", str(history(step_id))) == "1",
                "History file was rewritten")
        k.check(not k.git("diff", "--name-only", source, "HEAD", "--", "src", "test",
                          "script", "foundry.toml", "remappings.txt", str(PRODUCER)),
                "Code changed since local verification")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", help="Commit and push verified data")
    args = parser.parse_args()
    k.check(socket.gethostname().split(".")[0] == "fhc2" and os.geteuid() == 0,
            "Wrong execution host or user")
    with k.lock():
        head = k.ready()
        if args.publish:
            k.test_flow()
            k.check(not k.safe_path("automation/dev-flow/requests/STEP-01-final.json").exists(),
                    "A FINAL request already exists for STEP-01")
        k.check(all(shutil.which(x) for x in ("forge", "cast")), "Foundry tools missing")
        k.run("forge", "--version")
        k.run("cast", "--version")
        k.run("forge", "fmt", "--check")
        k.run("forge", "build", timeout=600)
        metrics = test_counts(k.run("forge", "test", "--color", "never", "-vv", timeout=600))
        metrics.update(build_pass=1, format_pass=1)
        k.check(k.ready() == head, "HEAD changed during tests")
        # A new producer run is explicit. Never overwrite an existing history file.
        directory = k.safe_path(k.REPORTS / "history")
        attempts = [int(p.stem.split("-")[-1]) for p in directory.glob(PREFIX + "*.json")
                    if ID.fullmatch(p.stem)]
        step_id = PREFIX + f"{max(attempts, default=0)+1:03d}"
        data = k.encode(result(step_id, head, metrics))
        print(data.decode().strip())
        if args.publish:
            k.publish_files(head, {history(step_id): data, k.LATEST: data},
                            f"gogit: record verified {step_id}")
            read_report(final=True)
            print("GOGIT=VERIFIED")
        else:
            print("PUBLICATION=DRY_RUN")


if __name__ == "__main__":
    k.execute(main)
