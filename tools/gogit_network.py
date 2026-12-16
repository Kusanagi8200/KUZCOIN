"""Publish a fixed-field, read-only Base Sepolia network check for STEP-02."""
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

STEP = "STEP-02"
PRODUCER = Path("tools/gogit_network.py")
PREFIX = "KUZCOIN-02-FHC2-NETWORK-"
ID = re.compile(PREFIX + r"[0-9]{3,6}")
RPC = "https://sepolia.base.org"
CHAIN_ID = 84532


def history(step_id):
    k.check(ID.fullmatch(step_id), "Invalid STEP-02 report identifier")
    return k.REPORTS / "history" / (step_id + ".json")


def result(step_id, commit, metrics):
    k.check(ID.fullmatch(step_id) and re.fullmatch(r"[0-9a-f]{40}", commit),
            "Invalid STEP-02 source")
    k.check(metrics == {"cast_present": 1, "rpc_pass": 1, "chain_id": CHAIN_ID}
            and all(type(value) is int for value in metrics.values()),
            "Base Sepolia acceptance checks incomplete")
    return {"schema_version": 1, "project": "KUZCOIN", "step": STEP,
            "step_id": step_id, "step_status": "PASS",
            "next_action": "REVIEW_STEP_02_WALLETS", "source_commit": commit,
            "provenance": "FHC2_LOCAL_BASE_SEPOLIA_RPC", "producer": str(PRODUCER),
            "producer_sha256": k.sha(k.committed(PRODUCER, ref=commit)),
            "metrics": metrics}


def read_report():
    data = k.committed(k.LATEST)
    report = json.loads(data)
    step_id = report["step_id"]
    k.check(k.committed(history(step_id)) == data, "STEP-02 history differs from latest")
    source = report["source_commit"]
    k.check(k.encode(result(step_id, source, report["metrics"])) == data,
            "Noncanonical STEP-02 report")
    origin = k.git("log", "-1", "--format=%H", "--", str(history(step_id)))
    k.check(k.git("rev-parse", origin + "^") == source, "Invalid STEP-02 lineage")
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(history(step_id))) == "1",
            "STEP-02 history was rewritten")
    k.check(not k.git("diff", "--name-only", source, "HEAD", "--", str(PRODUCER)),
            "STEP-02 producer changed since network verification")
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
        k.check(shutil.which("cast") is not None, "Cast unavailable in this shell")
        k.run("cast", "--version")
        output = k.run("cast", "chain-id", "--rpc-url", RPC, timeout=60).decode().strip()
        k.check(output == str(CHAIN_ID), "Unexpected or invalid Base Sepolia chain ID")
        k.check(k.ready() == head, "HEAD changed during network check")
        folder = k.safe_path(k.REPORTS / "history")
        attempts = [int(p.stem.split("-")[-1]) for p in folder.glob(PREFIX + "*.json")
                    if ID.fullmatch(p.stem)]
        step_id = PREFIX + f"{max(attempts, default=0)+1:03d}"
        metrics = {"cast_present": 1, "rpc_pass": 1, "chain_id": CHAIN_ID}
        data = k.encode(result(step_id, head, metrics))
        print(data.decode().strip())
        if args.publish:
            k.publish_files(head, {history(step_id): data, k.LATEST: data},
                            f"gogit: record verified {step_id}")
            read_report()
            print("GOGIT=VERIFIED")
        else:
            print("PUBLICATION=DRY_RUN")


if __name__ == "__main__":
    k.execute(main)
