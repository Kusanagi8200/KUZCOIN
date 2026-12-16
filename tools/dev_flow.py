"""Explicit KUZCOIN commands. No timer, automatic post or external relay."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
import kuz_git as k
import gogit_public as reports
import gogit_network as network

START, FINAL = "START-DEV-FLOW", "FINAL-DEV-FLOW"
FLOW = Path("automation/dev-flow")
DRAFT = Path(f"docs/discussions/steps/{k.STEP}-start.md")
DRAFT_SHA = "ed58f86dce72c7c287310397b4260b2bbdd02ace8f33ac61b1dfe2e8ce9a2a9f"
PREFIX = f"KUZCOIN | {k.STEP}"
CLOSE = f"## {PREFIX} - Final report"
CATEGORY = "Development Log"
BASE = 'repository(owner:"Kusanagi8200", name:"KUZCOIN")'
DISCUSSIONS = """
query($cursor:String) {
  repository(owner:"Kusanagi8200", name:"KUZCOIN") {
    discussions(first:100, after:$cursor) {
      nodes { id title body url createdAt author{login} category{id} }
      pageInfo { hasNextPage endCursor }
    }
  }
}"""
COMMENTS = """
query($id:ID!, $cursor:String) {
  node(id:$id) { ... on Discussion {
    comments(first:100, after:$cursor) {
      nodes { id body url createdAt author{login} }
      pageInfo { hasNextPage endCursor }
    }
  }}
}"""
CREATE = """mutation($input:CreateDiscussionInput!) {
  createDiscussion(input:$input) { discussion { id url } }
}"""
COMMENT = """mutation($input:AddDiscussionCommentInput!) {
  addDiscussionComment(input:$input) { comment { id url } }
}"""


def graphql(query, **variables):
    return k.api("graphql", {"query": query, "variables": variables})["data"]


def pages(query, root, key, **params):
    cursor = None
    seen = set()
    while True:
        page = graphql(query, cursor=cursor, **params)[root][key]
        yield from page["nodes"]
        info = page["pageInfo"]
        if not info["hasNextPage"]:
            return
        cursor = info["endCursor"]
        k.check(cursor and cursor not in seen, "Invalid pagination")
        seen.add(cursor)


def category():
    repo = graphql("query { " + BASE + " { id nameWithOwner discussionCategories(first:25)"
                   " { nodes { id name } pageInfo { hasNextPage } } } }")["repository"]
    k.check(repo["nameWithOwner"] == k.REPO, "Unexpected repository")
    cats = repo["discussionCategories"]
    ids = [node["id"] for node in cats["nodes"] if node["name"] == CATEGORY]
    k.check(not cats["pageInfo"]["hasNextPage"] and len(ids) == 1, "Check Development Log category")
    return repo["id"], ids[0]


def draft():
    data = k.committed(DRAFT)
    k.check(k.sha(data) == DRAFT_SHA, "Review the START draft before changing its digest")
    title, body = data.decode().split("\n", 1)
    k.check(title.startswith("# " + PREFIX + " - "), "Unexpected draft title")
    return title[2:], body.strip()


def find_one(items, body, url_pattern):
    k.check(len(items) <= 1, "Multiple matching posts")
    if not items:
        return None
    item = items[0]
    k.check((item.get("author") or {}).get("login") == k.OWNER
            and item["body"].replace("\r\n", "\n").strip() == body
            and re.fullmatch(url_pattern, item["url"]), "Conflicting GitHub post")
    return item


def find_start(cat_id, title, body):
    matches = [it for it in pages(DISCUSSIONS, "repository", "discussions")
               if it["title"].startswith(PREFIX + " - ")]
    item = find_one(matches, body, re.escape(k.URL) + r"/discussions/[1-9]\d*")
    if item:
        k.check(item["category"]["id"] == cat_id and item["title"] == title,
                "Unexpected title or category")
    return item


def find_final(thread, body):
    items = [it for it in pages(COMMENTS, "node", "comments", id=thread["id"])
             if CLOSE in it["body"]]
    return find_one(items, body, re.escape(thread["url"]) + r"#discussioncomment-[1-9]\d*")


def paths(command):
    name = k.STEP + ("-start.json" if command == START else "-final.json")
    return FLOW / "requests" / name, FLOW / "receipts" / name


def request(command, body, report=None):
    value = {"schema_version": 1, "command": command, "step": k.STEP,
             "body_sha256": k.sha(body.encode())}
    if report is not None:
        value["report"] = str(reports.history(report["step_id"]))
        value["report_sha256"] = k.sha(k.encode(report))
    return k.encode(value)


def receipt(command, data, item):
    req, _ = paths(command)
    k.check(k.committed(req) == data, "Request mismatch")
    commit = k.git("log", "-1", "--format=%H", "--", str(req))
    k.check(k.git("rev-list", "--count", "HEAD", "--", str(req)) == "1", "Request was changed")
    return k.encode({"schema_version": 1, "step": k.STEP, "command": command,
                     "request_sha256": k.sha(data), "source_commit": commit,
                     "github_url": item["url"], "published_at_utc": item["createdAt"],
                     "status": "PUBLISHED"})


def final_body(report):
    rel = reports.history(report["step_id"])
    origin = k.git("log", "-1", "--format=%H", "--", str(rel))
    metrics = report["metrics"]
    return (f"{CLOSE}\n\nLocal formatting and compilation passed. "
            f"Foundry reported {metrics['tests_passed']} passing tests, "
            f"{metrics['tests_failed']} failures and {metrics['tests_skipped']} skipped tests.\n\n"
            f"[Verified GOGIT report]({k.URL}/blob/{origin}/{rel})\n\n"
            "Next step is to review the local results. Wallet preparation and deployment "
            "require separate approval.")


def send(command, repo_id, cat_id, thread, title, body):
    if command == START:
        values = dict(repositoryId=repo_id, categoryId=cat_id, title=title, body=body)
        return graphql(CREATE, input=values)["createDiscussion"]["discussion"]
    values = dict(discussionId=thread["id"], body=body)
    return graphql(COMMENT, input=values)["addDiscussionComment"]["comment"]


def process(command, publish):
    head = k.ready()
    title, opening = draft()
    if not publish and command == START:
        print(title + "\n\n" + opening + "\nPUBLICATION=DRY_RUN")
        return
    repo_id, cat_id = category()
    thread = find_start(cat_id, title, opening)
    body, report = opening, None
    if command == FINAL:
        k.check(thread is not None, "No verified START")
        _, first = paths(START)
        k.check(k.committed(first) == receipt(START, request(START, opening), thread),
                "Missing or inconsistent START receipt")
        report = reports.read_report(final=True)
        body = final_body(report)
    data = request(command, body, report)
    req, rec = paths(command)
    item = thread if command == START else find_final(thread, body)
    pending = k.safe_path(req).exists()
    if pending:
        k.check(k.committed(req) == data, "Different request already recorded")
    if k.safe_path(rec).exists():
        k.check(pending and item and k.committed(rec) == receipt(command, data, item),
                "Receipt or remote publication differs")
        print("PUBLICATION=ALREADY_VERIFIED\nURL=" + item["url"])
        return
    # The committed request reserves this operation before the only permitted mutation.
    # An ambiguous write is reconciled by reading GitHub, never by blindly posting again.
    k.check(pending == bool(item), "Uncertain publication or unmatched post. Inspect before retry")
    if not publish:
        print(body + "\nPUBLICATION=DRY_RUN")
        return
    if not pending:
        head = k.publish_files(head, {req: data}, f"dev-flow: request {k.STEP} {command}")
        remote = send(command, repo_id, cat_id, thread, title, body)
        item = (find_start(cat_id, title, opening) if command == START else find_final(thread, body))
        k.check(item and all(item[key] == remote[key] for key in ("id", "url")),
                "Publication readback failed")
    verified = receipt(command, data, item)
    k.publish_files(head, {rec: verified}, f"dev-flow: verify {k.STEP} {command}")
    k.check(k.committed(rec) == verified, "Receipt readback failed")
    print("PUBLICATION=VERIFIED\nURL=" + item["url"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["GOGIT", START, FINAL])
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    with k.lock():
        if args.command == "GOGIT":
            k.check(not args.publish, "GOGIT is read-only")
            k.ready()
            step = json.loads(k.committed(k.LATEST)).get("step")
            if step == "STEP-07":
                import gogit_step07 as status
                report = status.read_report()
                k.check(k.encode(report) == k.committed(k.LATEST), "Latest differs")
            elif step == "STEP-06":
                import gogit_contract as contract
                report = contract.read_report()
                k.check(k.encode(report) == k.committed(k.LATEST), "Latest differs")
            else:
                k.check(step in (k.STEP, network.STEP), "Unknown report step")
                report = (reports if step == k.STEP else network).read_report()
            print(json.dumps(report, indent=2))
        else:
            if args.publish:
                k.test_flow()
            process(args.command, args.publish)


if __name__ == "__main__":
    k.execute(main)
