"""Explicit START and FINAL for the completed STEP-02 network checkpoint."""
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
START, FINAL = d.START, d.FINAL
FLOW = Path("automation/dev-flow")
DRAFT = Path("docs/discussions/steps/STEP-02-start.md")
DRAFT_SHA = "7e06e4d012fee4d8caa777dca22bb9336872d2b3e7f86d481aca2f1816849e21"
PREFIX = "KUZCOIN | STEP-02"
CLOSE = f"## {PREFIX} - Final network report"


def draft():
    data = k.committed(DRAFT)
    k.check(k.sha(data) == DRAFT_SHA, "Review the STEP-02 draft and digest before changing it")
    title, body = data.decode().split("\n", 1)
    k.check(title.startswith("# " + PREFIX + " - "), "Unexpected STEP-02 draft title")
    return title[2:], body.strip()


def find_start(cat_id, title, body):
    matches = [it for it in d.pages(d.DISCUSSIONS, "repository", "discussions")
               if it["title"].startswith(PREFIX + " - ")]
    item = d.find_one(matches, body, re.escape(k.URL) + r"/discussions/[1-9]\d*")
    if item:
        k.check(item["category"]["id"] == cat_id and item["title"] == title,
                "Unexpected STEP-02 title or category")
    return item


def find_final(thread, body):
    items = [it for it in d.pages(d.COMMENTS, "node", "comments", id=thread["id"])
             if CLOSE in it["body"]]
    return d.find_one(items, body, re.escape(thread["url"]) + r"#discussioncomment-[1-9]\d*")


def paths(command):
    name = STEP + ("-start.json" if command == START else "-final.json")
    return FLOW / "requests" / name, FLOW / "receipts" / name


def request(command, body, report=None):
    value = {"schema_version": 1, "command": command, "step": STEP,
             "body_sha256": k.sha(body.encode())}
    if report is not None:
        value["report"] = str(n.history(report["step_id"]))
        value["report_sha256"] = k.sha(k.encode(report))
    return k.encode(value)


def receipt(command, data, item):
    req, _ = paths(command)
    k.check(k.committed(req) == data, "STEP-02 request mismatch")
    commit = k.git("log", "-1", "--format=%H", "--", str(req))
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(req)) == "1",
            "STEP-02 request was changed")
    return k.encode({"schema_version": 1, "step": STEP, "command": command,
                     "request_sha256": k.sha(data), "source_commit": commit,
                     "github_url": item["url"], "published_at_utc": item["createdAt"],
                     "status": "PUBLISHED"})


def final_body(report):
    rel = n.history(report["step_id"])
    origin = k.git("log", "-1", "--format=%H", "--", str(rel))
    metrics = report["metrics"]
    return (f"{CLOSE}\n\nFHC2 verified Cast availability and the public Base Sepolia RPC. "
            f"The network returned chain ID {metrics['chain_id']} (expected 84532).\n\n"
            f"[Verified GOGIT network report]({k.URL}/blob/{origin}/{rel})\n\n"
            "This closes the read-only STEP-02 network checkpoint only. "
            "Separate deployer and treasury wallets, secure backups, test ETH, "
            "deployment simulation and any on-chain transaction remain pending.")


def process(command, publish):
    head = k.ready()
    title, opening = draft()
    if not publish and command == START:
        print(title + "\n\n" + opening + "\nPUBLICATION=DRY_RUN")
        return
    repo_id, cat_id = d.category()
    thread = find_start(cat_id, title, opening)
    body, report = opening, None
    if command == FINAL:
        k.check(thread is not None, "No verified STEP-02 START")
        _, start_rec = paths(START)
        k.check(k.committed(start_rec) == receipt(START, request(START, opening), thread),
                "Missing or inconsistent STEP-02 START receipt")
        report = n.read_report()
        k.check(report["step"] == STEP and report["step_status"] == "PASS",
                "STEP-02 network report is not PASS")
        body = final_body(report)
    data = request(command, body, report)
    req, rec = paths(command)
    item = thread if command == START else find_final(thread, body)
    pending = k.safe_path(req).exists()
    if pending:
        k.check(k.committed(req) == data, "Different STEP-02 request already recorded")
    if k.safe_path(rec).exists():
        k.check(pending and item and k.committed(rec) == receipt(command, data, item),
                "STEP-02 receipt or remote publication differs")
        print("PUBLICATION=ALREADY_VERIFIED\nURL=" + item["url"])
        return
    k.check(pending == bool(item), "Uncertain STEP-02 publication. Inspect before retry")
    if not publish:
        print(body + "\nPUBLICATION=DRY_RUN")
        return
    if not pending:
        head = k.publish_files(head, {req: data}, f"dev-flow: request {STEP} {command}")
        remote = d.send(command, repo_id, cat_id, thread, title, body)
        item = find_start(cat_id, title, opening) if command == START else find_final(thread, body)
        k.check(item and all(item[key] == remote[key] for key in ("id", "url")),
                "STEP-02 publication readback failed")
    verified = receipt(command, data, item)
    k.publish_files(head, {rec: verified}, f"dev-flow: verify {STEP} {command}")
    k.check(k.committed(rec) == verified, "STEP-02 receipt readback failed")
    print("PUBLICATION=VERIFIED\nURL=" + item["url"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=[START, FINAL])
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    with k.lock():
        if args.publish:
            k.test_flow()
        process(args.command, args.publish)


if __name__ == "__main__":
    k.execute(main)
