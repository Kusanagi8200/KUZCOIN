"""Publish the verified STEP-07 opening status without blockchain operations."""
import argparse
import json
from pathlib import Path
import kuz_git as k
import dev_flow_generic as g

REL = k.REPORTS / "history/KUZCOIN-07-START-001.json"

def collect():
    title, body = g.opening("STEP-07")
    req, rec = g.paths("STEP-07", g.d.START)
    data = g.request("STEP-07", g.d.START, body)
    _, cat = g.d.category()
    item = g.find_start("STEP-07", cat, title, body)
    k.check(item is not None, "Missing START discussion")
    raw = k.committed(rec)
    k.check(raw == g.receipt("STEP-07", g.d.START, data, item), "Invalid START receipt")
    final_req, final_rec = g.paths("STEP-06", g.d.FINAL)
    final = json.loads(k.committed(final_rec))
    k.check(final["status"] == "PUBLISHED" and final["step"] == "STEP-06"
            and final["command"] == g.d.FINAL
            and final["request_sha256"] == k.sha(k.committed(final_req)), "Invalid prior FINAL")
    return dict(schema_version=2, project="KUZCOIN", step="STEP-07",
                step_id="KUZCOIN-07-START-001", step_status="IN_PROGRESS",
                next_action="STEP_07_TRANSFER_PREFLIGHT", broadcast=False,
                start_receipt_sha256=k.sha(raw), github_url=item["url"],
                prior_final_receipt_sha256=k.sha(k.committed(final_rec)))

def read_report():
    report = collect()
    k.check(k.committed(REL) == k.encode(report), "START status differs")
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(REL)) == "1", "Status history changed")
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    with k.lock():
        head = k.ready()
        if k.safe_path(REL).exists():
            k.check(k.committed(k.LATEST) == k.encode(read_report()), "Latest differs")
            print("GOGIT=ALREADY_VERIFIED")
            return
        data = k.encode(collect())
        print(data.decode())
        if args.publish:
            k.test_flow()
            k.publish_files(head, {REL: data, k.LATEST: data}, "gogit: record STEP-07 opening")
            k.check(k.committed(k.LATEST) == k.encode(read_report()), "Latest differs")
            print("GOGIT=VERIFIED")

if __name__ == "__main__":
    k.execute(main)
