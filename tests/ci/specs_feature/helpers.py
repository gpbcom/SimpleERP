from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple, cast

# Third-party imports
from pydantic import JsonValue

REPO = "gpbcom/SimpleERP"
PR = 7
USER_FEATURE = 12
AUTHOR = "simpleerp-agents[bot]"
DRAFT_MARKER = "<!-- erp:specs-feature-draft -->"
LINK_MARKER = f"<!-- erp:specs-feature-link pr={PR} -->"
FEATURE_MARKER = f"<!-- erp:specs-feature pr={PR} -->"
BACKLOG = "OPT_backlog"
READY = "OPT_ready"
NEEDS_APPROVAL = "needs-maintainer-approval"
REPO_TOKEN = "repo-token"
PROJECT_TOKEN = "project-token"

World = Dict[str, JsonValue]
Calls = List[List[str]]
Outcome = Tuple["subprocess.CompletedProcess[str]", World, Calls]

FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: a spec pull request with its reviews, the permissions of
# its reviewers, comments, labelled issues, sub-issues and the items of one project. It logs every call, and refuses
# whatever the script must never do: a merge, a deletion, an edit.
import json, os, re, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps(args) + "\n")
with (here / "tokens.jsonl").open("a") as tokens:
    tokens.write(json.dumps(os.environ.get("GH_TOKEN", "")) + "\n")
fields = {}
multi = {}
for flag, value in zip(args, args[1:]):
    if flag in ("-f", "-F", "--raw-field", "--field") and "=" in value:
        key, _, raw = value.partition("=")
        fields[key] = raw
        multi.setdefault(key, []).append(raw)
text = " ".join(args)
method = args[args.index("-X") + 1] if "-X" in args else "GET"
path = next((a for a in args[1:] if a.startswith("repos/")), "")
base = "repos/%s/" % world["repo"]


def save():
    (here / "world.json").write_text(json.dumps(world))


def out(value):
    print(json.dumps(value))


def fail(message, code=1):
    print(message, file=sys.stderr)
    sys.exit(code)


def card(number):
    issue = world["issues"][str(number)]
    return {"number": int(number), "id": issue["id"], "node_id": issue["node_id"], "title": issue["title"],
            "body": issue["body"], "state": issue["state"], "labels": [{"name": n} for n in issue["labels"]]}


if args[0] != "api" or method not in ("GET", "POST") or "merge" in path or "DELETE" in text:
    fail("unexpected gh call: " + text, 2)

if args[1] == "graphql":
    if "addProjectV2ItemById" in text:
        node = re.search(r"NODE_\d+", text)
        if not node or world["project"] not in text:
            fail("bad addProjectV2ItemById: " + text, 2)
        item = "ITEM_" + node.group()[5:]
        world["items"][item] = {"content": node.group(), "status": None}
        save()
        out({"data": {"addProjectV2ItemById": {"item": {"id": item}}}})
    elif "updateProjectV2ItemFieldValue" in text:
        item = re.search(r"ITEM_\d+", text)
        options = [o for o in world["options"].values() if o in text]
        if not item or item.group() not in world["items"] or world["field"] not in text or len(options) != 1:
            fail("bad updateProjectV2ItemFieldValue: " + text, 2)
        world["items"][item.group()]["status"] = options[0]
        save()
        out({"data": {"updateProjectV2ItemFieldValue": {"projectV2Item": {"id": item.group()}}}})
    else:
        fail("unexpected graphql call: " + text, 2)
    sys.exit(0)

pulls = base + "pulls/"
if path.startswith(pulls):
    rest = path[len(pulls):]
    if rest.endswith("/reviews"):
        out(world["reviews"].get(rest.split("/")[0], []))
    else:
        out(world["prs"][rest])
elif path.startswith(base + "collaborators/"):
    login = path[len(base + "collaborators/"):].split("/")[0]
    out({"permission": world["permissions"].get(login, "read")})
elif path.startswith(base + "labels"):
    if method == "POST":
        world["labels"].append(fields["name"])
        save()
        out({"name": fields["name"]})
    else:
        name = path[len(base + "labels/"):]
        if name not in world["labels"]:
            fail("gh: Not Found (HTTP 404)")
        out({"name": name})
elif path.startswith(base + "issues?"):
    out([card(n) for n, i in world["issues"].items() if "SPECS" in i["labels"]])
elif path == base + "issues" and method == "POST":
    world["next"] += 1
    number = world["next"]
    world["issues"][str(number)] = {
        "id": 1000 + number, "node_id": "NODE_%d" % number, "title": fields["title"], "body": fields["body"],
        "state": "open", "labels": multi.get("labels[]", [])}
    save()
    out(card(number))
elif re.fullmatch(re.escape(base) + r"issues/\d+/comments", path):
    number = path.split("/")[-2]
    comments = world["comments"].setdefault(number, [])
    if method == "POST":
        comments.append({"user": {"login": world["agent"]}, "body": fields["body"]})
        save()
        out({"id": len(comments)})
    else:
        out(comments)
elif re.fullmatch(re.escape(base) + r"issues/\d+/sub_issues", path):
    number = path.split("/")[-2]
    linked = world["sub_issues"].setdefault(number, [])
    if method == "POST":
        child = next(n for n, i in world["issues"].items() if str(i["id"]) == fields["sub_issue_id"])
        linked.append(child)
        save()
        out(card(child))
    else:
        out([card(n) for n in linked])
else:
    fail("unexpected gh call: " + text, 2)
"""


def draft_payload(tickets: int = 2) -> Dict[str, JsonValue]:
    """Return a valid draft with ``tickets`` tickets."""
    cards: List[JsonValue] = [
        {
            "title": f"Ticket {i}",
            "delivers": f"What ticket {i} delivers.",
            "where": f"backend/services/invoices/part_{i}/",
            "done_when": f"Check {i} passes.",
        }
        for i in range(1, tickets + 1)
    ]
    return {"title": "Invoice approvals", "summary": "Let a manager approve invoices.", "tickets": cards}


def draft_comment(payload: JsonValue, login: str = AUTHOR) -> Dict[str, JsonValue]:
    """Return the issue comment of ``login`` that holds ``payload`` in its json block."""
    body = f"{DRAFT_MARKER}\n```json\n{json.dumps(payload, indent=2)}\n```\n"
    return {"user": {"login": login}, "body": body}


def base_world() -> World:
    """Return a maintainer-approved spec pull request #7 of the USER feature #12, with a good draft of two tickets."""
    user_feature: Dict[str, JsonValue] = {
        "id": 1000 + USER_FEATURE,
        "node_id": f"NODE_{USER_FEATURE}",
        "title": "Approve invoices",
        "body": "A customer request.",
        "state": "open",
        "labels": ["USER-FEATURE-REQUEST"],
    }
    pull: Dict[str, JsonValue] = {
        "head": {"ref": f"feature/specs-{USER_FEATURE}", "repo": {"full_name": REPO}},
        "body": f"Specs for the feature.\n<!-- erp:user-feature={USER_FEATURE} -->\n",
    }
    reviews: List[JsonValue] = [{"user": {"login": "maint"}, "state": "APPROVED"}]
    return {
        "repo": REPO,
        "agent": AUTHOR,
        "project": "PROJ_1",
        "field": "FIELD_status",
        "options": {"backlog": BACKLOG, "ready": READY, "planned": "OPT_planned"},
        "prs": {str(PR): pull},
        "reviews": {str(PR): reviews},
        "permissions": {"maint": "maintain", "boss": "admin", "writer": "write"},
        "comments": {str(PR): [draft_comment(draft_payload())], str(USER_FEATURE): []},
        "issues": {str(USER_FEATURE): user_feature},
        "labels": ["USER-FEATURE-REQUEST"],
        "sub_issues": {},
        "items": {},
        "next": 100,
    }


def bad_payload(case: str) -> Dict[str, JsonValue]:
    """Return a draft spoiled in the way ``case`` names."""
    payload = draft_payload()
    tickets = cast(List[Dict[str, JsonValue]], payload["tickets"])
    match case:
        case "blank_title":
            payload["title"] = "   "
        case "empty_summary":
            payload["summary"] = ""
        case "blank_ticket_delivers":
            tickets[0]["delivers"] = " "
        case "empty_ticket_done_when":
            tickets[1]["done_when"] = ""
        case "missing_ticket_where":
            del tickets[0]["where"]
        case "unknown_key":
            payload["owner"] = "me"
        case "unknown_ticket_key":
            tickets[0]["estimate"] = "3 days"
        case "no_tickets":
            payload["tickets"] = []
        case _:
            raise ValueError(case)
    return payload


def refused_world(case: str) -> World:
    """Return ``base_world`` spoiled in the way ``case`` names, so that the script must refuse it."""
    world = base_world()
    pull = cast(Dict[str, Dict[str, JsonValue]], world["prs"])[str(PR)]
    head = cast(Dict[str, JsonValue], pull["head"])
    reviews = cast(Dict[str, List[JsonValue]], world["reviews"])[str(PR)]
    comments = cast(Dict[str, List[JsonValue]], world["comments"])[str(PR)]
    match case:
        case "no_review":
            reviews.clear()
        case "write_only_reviewer":
            reviews[:] = [{"user": {"login": "writer"}, "state": "APPROVED"}]
        case "maintainer_latest_review_asks_for_changes":
            reviews.append({"user": {"login": "maint"}, "state": "CHANGES_REQUESTED"})
        case "maintainer_only_commented":
            reviews[:] = [{"user": {"login": "maint"}, "state": "COMMENTED"}]
        case "wrong_head_ref":
            head["ref"] = "feature/other"
        case "head_ref_of_another_kind":
            head["ref"] = "feature/specs-abc"
        case "fork_head":
            head["repo"] = {"full_name": "someone/SimpleERP"}
        case "marker_missing":
            pull["body"] = "Specs for the feature."
        case "marker_of_another_feature":
            pull["body"] = "<!-- erp:user-feature=99 -->"
        case "draft_by_another_author":
            comments[:] = [draft_comment(draft_payload(), login="someone")]
        case "no_draft":
            comments.clear()
        case "unreadable_json":
            comments[:] = [{"user": {"login": AUTHOR}, "body": f"{DRAFT_MARKER}\n```json\n{{not json\n```"}]
        case "no_json_block":
            comments[:] = [{"user": {"login": AUTHOR}, "body": f"{DRAFT_MARKER}\nno block here"}]
        case _:
            comments[:] = [draft_comment(bad_payload(case))]
    return world


def run_specs_feature(
    tmp_path: Path, world: World, pr: int = PR, author: str = AUTHOR, project_token: str = PROJECT_TOKEN
) -> Outcome:
    """Run ``specs_feature.py`` with the stand-in gh over ``world``, and return the result, the world and the calls."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(world), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    (bin_dir / "tokens.jsonl").write_text("", encoding="utf-8")
    board = tmp_path / "board.json"
    status = {"backlog": BACKLOG, "ready": READY, "planned": "OPT_planned"}
    project = {"id": "PROJ_1", "status_field": "FIELD_status", "status": status}
    board.write_text(json.dumps({"project": project}), encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "specs" / "specs_feature.py"
    env = {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
        "GH_TOKEN": REPO_TOKEN,
        "PROJECT_TOKEN": project_token,
    }
    result = subprocess.run(
        [sys.executable, str(script), "--repo", REPO, "--pr", str(pr), "--author", author, "--board", str(board)],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    after = cast(World, json.loads((bin_dir / "world.json").read_text(encoding="utf-8")))
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return result, after, [cast(List[str], json.loads(line)) for line in lines]


def call_tokens(tmp_path: Path) -> List[str]:
    """Return the ``GH_TOKEN`` each call of the last run received, in the order of the calls."""
    lines = (tmp_path / "bin" / "tokens.jsonl").read_text(encoding="utf-8").splitlines()
    return [cast(str, json.loads(line)) for line in lines]


def specs_issues(world: World) -> Dict[str, Dict[str, JsonValue]]:
    """Return the issues of ``world`` that carry the ``SPECS`` label, by number."""
    issues = cast(Dict[str, Dict[str, JsonValue]], world["issues"])
    return {n: i for n, i in issues.items() if "SPECS" in cast(List[str], i["labels"])}


def feature_number(world: World) -> Optional[str]:
    """Return the number of the SPECS feature issue of ``world``, or None."""
    for number, issue in specs_issues(world).items():
        if FEATURE_MARKER in str(issue["body"]):
            return number
    return None


def ticket_numbers(world: World) -> List[str]:
    """Return the numbers of the SPECS ticket issues of ``world``, in creation order."""
    return [n for n, i in specs_issues(world).items() if "erp:specs-ticket" in str(i["body"])]


def status_of(world: World, number: str) -> Optional[str]:
    """Return the project status option of issue ``number``, or None when it has no card."""
    node = cast(Dict[str, Dict[str, JsonValue]], world["issues"])[number]["node_id"]
    items = cast(Dict[str, Dict[str, JsonValue]], world["items"])
    for item in items.values():
        if item["content"] == node:
            return cast(Optional[str], item["status"])
    return None


def posts(calls: Calls, path: str) -> Calls:
    """Return the POST calls to ``repos/<REPO>/<path>``."""
    target = f"repos/{REPO}/{path}"
    return [call for call in calls if "POST" in call and target in call]


def graphql_calls(calls: Calls, mutation: str) -> Calls:
    """Return the ``gh api graphql`` calls that run ``mutation``."""
    return [call for call in calls if call[:2] == ["api", "graphql"] and mutation in " ".join(call)]


def mentions(calls: Calls, *parts: str) -> Calls:
    """Return the calls whose text holds every one of ``parts``."""
    return [call for call in calls if all(part in " ".join(call) for part in parts)]
