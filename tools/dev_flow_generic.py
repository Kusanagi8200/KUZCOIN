"""Generic START/FINAL engine for reviewed KUZCOIN steps."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True

import kuz_git as k
import dev_flow as d

# Register reviewed FINAL validators explicitly.
def wallet_final():
    reports = []
    for name, step_id in (
        ("wallet-create", "WALLET-CREATE"),
        ("wallet-funding", "WALLET-FUNDING"),
        ("cost-estimate", "COST-ESTIMATE"),
    ):
        rel = k.REPORTS / f"step03-{name}-001.json"
        raw = k.committed(rel)
        report = json.loads(raw)
        k.check(raw == k.encode(report), "Noncanonical evidence")
        k.check(k.git("rev-list", "--count", "HEAD", "--", str(rel)) == "1",
                "Evidence history changed")
        k.check(report["project"] == "KUZCOIN" and report["step"] == "STEP-03"
                and report["step_id"] == f"KUZCOIN-03-{step_id}-001"
                and report["step_status"] == "PASS"
                and report["chain_id"] == 84532
                and report["deployment"] == "NOT_PERFORMED", "Invalid STEP-03 evidence")
        reports.append(report)
    creation, funding, cost = reports
    addresses = creation["public_addresses"]
    k.check(set(addresses) == {"deployer", "treasury"}
            and all(re.fullmatch(r"0x[0-9a-fA-F]{40}", a) for a in addresses.values())
            and len({a.lower() for a in addresses.values()}) == 2
            and creation["encrypted_keystores"] == 2
            and creation["distinct_addresses"] == 2
            and all(creation[key] == "PASS" for key in
                    ("permissions", "backup_integrity", "decryption_validation")),
            "Wallet validation failed")
    k.check(funding["deployer_funded"] is True
            and funding["balances_wei"]["deployer"] > 0, "Funding missing")
    estimated = cost["estimated_cost_wei"]
    k.check(type(estimated) is int and estimated > 0
            and cost["safety_multiplier"] == 2
            and cost["required_balance_wei"] == 2 * estimated
            and cost["deployer_balance_wei"] >= 2 * estimated
            and cost["funding_sufficient"] is True
            and cost["simulation"] == "PASS" and cost["broadcast"] is False,
            "Cost validation failed")
    return cost, k.REPORTS / "step03-cost-estimate-001.json"


def simulation_final():
    rel = k.REPORTS / "step04-simulation-001.json"
    raw = k.committed(rel)
    report = json.loads(raw)
    wallets = json.loads(k.committed(k.REPORTS / "step03-wallet-create-001.json"))
    k.check(raw == k.encode(report)
            and report["project"] == "KUZCOIN"
            and report["step"] == "STEP-04"
            and report["step_id"] == "KUZCOIN-04-SIMULATION-001"
            and report["chain_id"] == 84532
            and report["public_addresses"] == wallets["public_addresses"]
            and all(report[key] == "PASS" for key in
                    ("format", "build", "contract_tests", "dev_flow_tests", "simulation"))
            and report["broadcast"] is False
            and report["deployment"] == "NOT_PERFORMED",
            "Invalid simulation evidence")
    for field, path in (("contract_sha256", "src/KuzCoin.sol"),
                        ("deploy_script_sha256", "script/DeployKuzCoin.s.sol")):
        k.check(report[field] == k.sha(k.committed(Path(path))), "Source changed")
    cost = report["estimated_cost_wei"]
    k.check(type(cost) is int and cost > 0
            and report["safety_multiplier"] == 2
            and report["required_balance_wei"] == 2 * cost
            and report["deployer_balance_wei"] >= 2 * cost
            and report["funding_sufficient"] is True, "Funding insufficient")
    return report, rel


def deployment_final():
    rel = k.REPORTS / "step05-deployment-001.json"
    raw = k.committed(rel)
    report = json.loads(raw)
    wallets = json.loads(k.committed(k.REPORTS / "step03-wallet-create-001.json"))
    addresses = wallets["public_addresses"]
    k.check(raw == k.encode(report)
            and report["project"] == "KUZCOIN"
            and report["step"] == "STEP-05"
            and report["step_id"] == "KUZCOIN-05-DEPLOYMENT-001"
            and report["step_status"] == "PASS"
            and report["chain_id"] == 84532
            and report["deployer_address"] == addresses["deployer"]
            and report["treasury_address"] == addresses["treasury"]
            and report["deployment"] == "CONFIRMED"
            and report["transaction_status"] == "SUCCESS"
            and report["deployer_nonce"] == 1
            and report["bytecode_present"] is True
            and re.fullmatch(r"0x[0-9a-fA-F]{40}", report["contract_address"])
            and report["contract_address"].lower() not in {a.lower() for a in addresses.values()}
            and re.fullmatch(r"0x[0-9a-fA-F]{64}", report["transaction_hash"])
            and re.fullmatch(r"[0-9a-f]{64}", report["bytecode_sha256"]),
            "Invalid deployment evidence")
    return report, rel


def contract_final():
    import gogit_contract as contract
    return contract.read_report(), contract.REL


VALIDATORS = {"STEP-03": wallet_final, "STEP-04": simulation_final,
              "STEP-05": deployment_final, "STEP-06": contract_final}

def validate_step(step):
    k.check(re.fullmatch(r"STEP-[0-9]{2}", step)
            and int(step[-2:]) >= 3, "Unsupported generic step")
    return step

def paths(step, command):
    validate_step(step)
    k.check(command in (d.START, d.FINAL), "Invalid command")
    suffix = "start" if command == d.START else "final"
    name = f"{step}-{suffix}.json"
    return d.FLOW / "requests" / name, d.FLOW / "receipts" / name

def opening(step):
    rel = Path(f"docs/discussions/steps/{step}-start.md")
    raw = k.committed(rel)
    title, body = raw.decode().split("\n", 1)
    k.check(title.startswith(f"# KUZCOIN | {step} - "),
            "Invalid START title")
    k.check(bool(body.strip()), "Empty START body")
    return title[2:], body.strip()

def request(step, command, body, evidence=None):
    value = {
        "schema_version": 1,
        "step": validate_step(step),
        "command": command,
        "body_sha256": k.sha(body.encode()),
    }
    if evidence is not None:
        value.update(evidence)
    return k.encode(value)

def receipt(step, command, data, item):
    req, _ = paths(step, command)
    k.check(k.committed(req) == data, "Request mismatch")
    commit = k.git("log", "-1", "--format=%H", "--", str(req))
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(req)) == "1",
            "Request changed")
    return k.encode({
        "schema_version": 1,
        "step": step,
        "command": command,
        "request_sha256": k.sha(data),
        "source_commit": commit,
        "github_url": item["url"],
        "published_at_utc": item["createdAt"],
        "status": "PUBLISHED",
    })

def find_start(step, cat_id, title, body):
    matches = [
        item for item in d.pages(d.DISCUSSIONS, "repository", "discussions")
        if item["title"].startswith(f"KUZCOIN | {step} - ")
    ]
    item = d.find_one(matches, body,
                      re.escape(k.URL) + r"/discussions/[1-9][0-9]*")
    if item:
        k.check(item["title"] == title and item["category"]["id"] == cat_id,
                "Unexpected Discussion")
    return item

def find_final(step, thread, body):
    marker = f"## KUZCOIN | {step} - Final report"
    matches = [
        item for item in d.pages(d.COMMENTS, "node", "comments", id=thread["id"])
        if marker in item["body"]
    ]
    return d.find_one(matches, body,
                      re.escape(thread["url"]) + r"#discussioncomment-[1-9][0-9]*")

def final_evidence(step):
    k.check(step in VALIDATORS, "No reviewed FINAL validator")
    report, rel = VALIDATORS[step]()
    k.check(report["step"] == step and report["step_status"] == "PASS",
            "Invalid FINAL evidence")
    raw = k.committed(rel)
    k.check(raw == k.encode(report), "Evidence differs")
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(rel)) == "1",
            "Evidence history changed")
    origin = k.git("log", "-1", "--format=%H", "--", str(rel))
    body = (
        f"## KUZCOIN | {step} - Final report\n\n"
        "The registered acceptance validator passed.\n\n"
        f"[Verified GOGIT report]({k.URL}/blob/{origin}/{rel})"
    )
    return body, {"report": str(rel), "report_sha256": k.sha(raw)}

def process(step, command, publish=False, resume=False):
    validate_step(step)
    head = k.ready()
    title, start_body = opening(step)
    repo_id, cat_id = d.category()
    thread = find_start(step, cat_id, title, start_body)
    evidence = None

    if command == d.FINAL:
        k.check(thread is not None, "Missing START")
        _, start_rec = paths(step, d.START)
        start_data = request(step, d.START, start_body)
        k.check(k.committed(start_rec) ==
                receipt(step, d.START, start_data, thread),
                "Invalid START receipt")
        body, evidence = final_evidence(step)
    else:
        body = start_body

    data = request(step, command, body, evidence)
    req, rec = paths(step, command)

    def lookup():
        if command == d.START:
            return find_start(step, cat_id, title, body)
        return find_final(step, thread, body)

    item = lookup()
    pending = k.safe_path(req).exists()
    if pending:
        k.check(k.committed(req) == data, "Conflicting request")
    if k.safe_path(rec).exists():
        k.check(pending and item and
                k.committed(rec) == receipt(step, command, data, item),
                "Invalid publication receipt")
        print("PUBLICATION=ALREADY_VERIFIED")
        return

    k.check(not resume or pending, "Resume requires a committed request")
    k.check(not item or pending, "Discussion without request; stop")
    k.check(not pending or item or resume, "Uncertain publication; explicit resume required")
    if pending:
        k.check(k.git("rev-list", "--count", "HEAD", "--", str(req)) == "1",
                "Request changed")
    if not publish:
        print(body)
        print("PUBLICATION=DRY_RUN")
        return

    if not pending:
        head = k.publish_files(
            head, {req: data}, f"dev-flow: request {step} {command}")
    if not item:
        k.check(k.ready() == head, "Base changed before publication")
        k.check(lookup() is None, "Discussion appeared; inspect before retry")
        remote = d.send(command, repo_id, cat_id, thread, title, body)
        item = lookup()
        k.check(item and all(item[key] == remote[key]
                            for key in ("id", "url")),
                "Publication readback failed")

    verified = receipt(step, command, data, item)
    k.publish_files(head, {rec: verified},
                    f"dev-flow: verify {step} {command}")
    k.check(k.committed(rec) == verified, "Receipt readback failed")
    print("PUBLICATION=VERIFIED")
    print("URL=" + item["url"])

# Only reviewed transitions are enabled.
TRANSITIONS = {"STEP-03": "STEP-04", "STEP-04": "STEP-05", "STEP-05": "STEP-06", "STEP-06": "STEP-07"}


def transition(step, publish=False):
    k.check(step in TRANSITIONS, "No reviewed transition")
    successor = TRANSITIONS[step]
    k.ready()
    opening(successor)
    process(step, d.FINAL, publish)
    if not publish:
        print("NEXT_STEP=" + successor)
        print("TRANSITION=DRY_RUN")
        return
    _, rec = paths(step, d.FINAL)
    k.check(k.safe_path(rec).is_file(), "Missing FINAL receipt")
    process(successor, d.START, True)
    _, rec = paths(successor, d.START)
    k.check(k.safe_path(rec).is_file(), "Missing successor START receipt")
    print("NEXT_STEP=" + successor)
    print("TRANSITION=VERIFIED")
    print("DEPLOYMENT_AUTHORIZED=NO")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=[d.START, d.FINAL, "ADVANCE"])
    parser.add_argument("--step", required=True)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--resume", action="store_true",
                        help="Explicitly resume a reviewed committed request")
    args = parser.parse_args()
    if args.resume and args.command != d.START:
        parser.error("--resume is restricted to START")
    with k.lock():
        if args.publish:
            k.test_flow()
        if args.command == "ADVANCE" or (args.command == d.FINAL and args.step in TRANSITIONS):
            transition(args.step, args.publish)
        else:
            process(args.step, args.command, args.publish, resume=args.resume)

if __name__ == "__main__":
    k.execute(main)
