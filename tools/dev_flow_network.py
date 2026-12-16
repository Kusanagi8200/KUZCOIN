"""Publish one FINAL Discussion for the verified STEP-02 network checkpoint."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import kuz_git as k
import dev_flow as d
import gogit_network as n

STEP = n.STEP
FINAL = d.FINAL
TITLE = "KUZCOIN | STEP-02 - Final network report"
REQUEST = Path("automation/dev-flow/requests/STEP-02-final.json")
RECEIPT = Path("automation/dev-flow/receipts/STEP-02-final.json")


def final_body(report):
    rel = n.history(report["step_id"])
    origin = k.git("log", "-1", "--format=%H", "--", str(rel))
    chain_id = report["metrics"]["chain_id"]
    return ("## STEP-02 - Final network checkpoint\n\n"
            "The read-only FHC2 network check passed: Cast was available in the execution "
            f"shell, the public Base Sepolia RPC responded, and chain ID {chain_id} "
            "matched the expected 84532.\n\n"
            f"[Verified GOGIT network report]({k.URL}/blob/{origin}/{rel})\n\n"
            "This FINAL closes the network checkpoint only. Separate deployer and treasury "
            "wallets, secure backups, test ETH, deployment simulation and any on-chain "
            "transaction remain pending. No wallet keys or raw terminal output are published.")


def find_final(cat_id, body):
    matches = [it for it in d.pages(d.DISCUSSIONS, "repository", "discussions")
               if it["title"].startswith("KUZCOIN | STEP-02 - ")]
    item = d.find_one(matches, body, re.escape(k.URL) + r"/discussions/[1-9]\d*")
    if item:
        k.check(item["category"]["id"] == cat_id and item["title"] == TITLE,
                "Unexpected STEP-02 Discussion title or category")
    return item


def request(body, report):
    value = {"schema_version": 1, "command": FINAL, "step": STEP,
             "body_sha256": k.sha(body.encode()),
             "report": str(n.history(report["step_id"])),
             "report_sha256": k.sha(k.encode(report))}
    return k.encode(value)


def receipt(data, item):
    k.check(k.committed(REQUEST) == data, "STEP-02 FINAL request mismatch")
    commit = k.git("log", "-1", "--format=%H", "--", str(REQUEST))
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(REQUEST)) == "1",
            "STEP-02 FINAL request was changed")
    return k.encode({"schema_version": 1, "step": STEP, "command": FINAL,
                     "request_sha256": k.sha(data), "source_commit": commit,
                     "github_url": item["url"], "published_at_utc": item["createdAt"],
                     "status": "PUBLISHED"})


def process(publish):
    head = k.ready()
    report = n.read_report()
    k.check(report["step"] == STEP and report["step_status"] == "PASS",
            "STEP-02 network report is not PASS")
    body = final_body(report)
    data = request(body, report)
    repo_id, cat_id = d.category()
    item = find_final(cat_id, body)
    pending = k.safe_path(REQUEST).exists()
    if pending:
        k.check(k.committed(REQUEST) == data, "Different STEP-02 FINAL request already recorded")
    if k.safe_path(RECEIPT).exists():
        k.check(pending and item and k.committed(RECEIPT) == receipt(data, item),
                "STEP-02 FINAL receipt or remote publication differs")
        print("PUBLICATION=ALREADY_VERIFIED\nURL=" + item["url"])
        return
    k.check(pending == bool(item), "Uncertain STEP-02 FINAL publication. Inspect before retry")
    if not publish:
        print(TITLE + "\n\n" + body + "\nPUBLICATION=DRY_RUN")
        return
    if not pending:
        head = k.publish_files(head, {REQUEST: data}, "dev-flow: request STEP-02 FINAL")
        values = dict(repositoryId=repo_id, categoryId=cat_id, title=TITLE, body=body)
        remote = d.graphql(d.CREATE, input=values)["createDiscussion"]["discussion"]
        item = find_final(cat_id, body)
        k.check(item and all(item[key] == remote[key] for key in ("id", "url")),
                "STEP-02 FINAL readback failed")
    verified = receipt(data, item)
    k.publish_files(head, {RECEIPT: verified}, "dev-flow: verify STEP-02 FINAL")
    k.check(k.committed(RECEIPT) == verified, "STEP-02 FINAL receipt readback failed")
    print("PUBLICATION=VERIFIED\nURL=" + item["url"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=[FINAL])
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    with k.lock():
        if args.publish:
            k.test_flow()
        process(args.publish)


if __name__ == "__main__":
    k.execute(main)
