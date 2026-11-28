from __future__ import annotations

# Standard library imports
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, cast

# Third-party imports
from pydantic import JsonValue

# First-party imports
from tests.ci.approval_guard.guarding import Guarding

REPO = "gpbcom/SimpleERP"
LABEL = "needs-maintainer-approval"
BACKLOG = "📥 Backlog"
READY = "✅ Ready"
AGENTS = "simpleerp-agents[bot]"
INTAKE = "simpleerp-intake[bot]"
CARD = "PVTI_12"
GITHUB_TOKEN = "github-token"
PROJECT_TOKEN = "project-token"
FAKE_GH = r"""#!/usr/bin/env python3
# A stand-in for gh over a small GitHub kept in world.json: issues, project cards, projects, collaborator roles.
import json, os, sys
from pathlib import Path

here = Path(__file__).resolve().parent
world = json.loads((here / "world.json").read_text())
args = sys.argv[1:]
with (here / "calls.jsonl").open("a") as log:
    log.write(json.dumps({"argv": args, "token": os.environ.get("GH_TOKEN", "")}) + "\n")
fields = {}
for flag, value in zip(args, args[1:]):
    if flag in ("-f", "-F") and "=" in value:
        key, _, raw = value.partition("=")
        fields[key] = raw
issues, items, projects = world["issues"], world["items"], world["projects"]
text = " ".join(args)

def save():
    (here / "world.json").write_text(json.dumps(world))

def project(project_id):
    return next(p for p in projects if p["id"] == project_id)

def value_of(item):
    options = project(item["project"])["field"]["options"]
    option = next((o for o in options if o["name"] == item["status"]), None)
    return {"name": item["status"], "optionId": option["id"]} if option else None

def head(item):
    return {"id": item["id"], "project": {"id": item["project"], "title": project(item["project"])["title"]},
            "fieldValueByName": value_of(item)}

def reply(data):
    print(json.dumps({"data": data}))

if args[:2] == ["api", "graphql"]:
    query = fields["query"]
    if "updateProjectV2ItemFieldValue" in query:
        options = project(fields["project"])["field"]["options"]
        items[fields["item"]]["status"] = next(o["name"] for o in options if o["id"] == fields["option"])
        save()
        reply({"updateProjectV2ItemFieldValue": {"projectV2Item": {"id": fields["item"]}}})
    elif "projectItems(" in query:
        number = int(fields["number"])
        issue = issues[str(number)]
        mine = [{"id": k, **v} for k, v in items.items() if v.get("issue") == number]
        node = {"number": number, "state": issue["state"], "labels": {"nodes": [{"name": n} for n in issue["labels"]]},
                "projectItems": {"nodes": [head(i) for i in mine]}}
        reply({"repository": {"issue": node}})
    elif "node(id:" in query:
        found = items.get(fields["item"])
        if found is None:
            reply({"node": None})
        else:
            item = {"id": fields["item"], **found}
            content = {}
            if found.get("issue") is not None:
                issue = issues[str(found["issue"])]
                content = {"number": found["issue"], "state": issue["state"],
                           "repository": {"nameWithOwner": found["repo"]},
                           "labels": {"nodes": [{"name": n} for n in issue["labels"]]}}
            reply({"node": {**head(item), "content": content}})
    elif "projectsV2(" in query:
        nodes = [p for p in projects if p["title"] == fields["title"]]
        reply({"user": {"projectsV2": {"nodes": nodes}}})
    elif "issues(first:100" in query:
        label = "needs-maintainer-approval"
        nodes = [{"number": int(n)} for n, i in issues.items() if i["state"] == "OPEN" and label in i["labels"]]
        reply({"repository": {"issues": {"nodes": nodes, "pageInfo": {"hasNextPage": False, "endCursor": None}}}})
    else:
        print("unexpected query: " + query, file=sys.stderr)
        sys.exit(2)
elif args[0] == "api" and args[1].endswith("/permission"):
    login = args[1].split("/")[-2]
    if login not in world["roles"]:
        print("gh: Not Found (HTTP 404)", file=sys.stderr)
        sys.exit(1)
    print(json.dumps({"role_name": world["roles"][login]}))
elif args[:3] == ["api", "-X", "POST"] and args[3].endswith("/labels"):
    issue = issues[args[3].split("/")[-2]]
    if fields["labels[]"] not in issue["labels"]:
        issue["labels"].append(fields["labels[]"])
    save()
elif args[:3] == ["api", "-X", "POST"] and args[3].endswith("/comments"):
    world.setdefault("comments", []).append(fields["body"])
    save()
else:
    print("unexpected gh call: " + text, file=sys.stderr)
    sys.exit(2)
"""


def options(prefix: str) -> List[JsonValue]:
    names = [BACKLOG, READY, "🔄 Running"]
    return [{"id": f"{prefix}_{index}", "name": name} for index, name in enumerate(names)]


def issue_entry(labelled: bool = True) -> Dict[str, JsonValue]:
    return {"state": "OPEN", "labels": [LABEL] if labelled else []}


def card(status: str = READY, number: Optional[int] = 12, project: str = "PVT_1", repo: str = REPO) -> JsonValue:
    return {"issue": number, "project": project, "status": status, "repo": repo}


def world(
    status: str = READY,
    labelled: bool = True,
    number: Optional[int] = 12,
    project: str = "PVT_1",
    repo: str = REPO,
) -> Dict[str, JsonValue]:
    """Return the board with issue #12, labelled or not, on card ``PVTI_12``."""
    projects: List[JsonValue] = [
        {"id": "PVT_1", "title": "SimpleERP roadmap", "field": {"id": "FLD_1", "options": options("OPT")}},
        {"id": "PVT_2", "title": "Another board", "field": {"id": "FLD_2", "options": options("ALT")}},
    ]
    roles: Dict[str, JsonValue] = {"maintainer-user": "maintain", "admin-user": "admin", "writer": "write"}
    return {
        "issues": {"12": issue_entry(labelled)},
        "items": {CARD: card(status, number, project, repo)},
        "projects": projects,
        "roles": roles,
    }


def add_issue(board: Dict[str, JsonValue], number: int, status: str, labelled: bool = True) -> str:
    """Add issue ``number`` with a card on the board, and return the card's id."""
    cast(Dict[str, JsonValue], board["issues"])[str(number)] = issue_entry(labelled)
    name = f"PVTI_{number}"
    cast(Dict[str, JsonValue], board["items"])[name] = card(status, number)
    return name


def sender(login: str) -> Dict[str, JsonValue]:
    return {"login": login, "type": "Bot" if login.endswith("[bot]") else "User"}


def label_event(action: str, login: str, label: str = LABEL, number: int = 12) -> Dict[str, JsonValue]:
    """Return an ``issues`` event: ``labeled`` or ``unlabeled`` of ``label`` on issue ``number``."""
    return {"action": action, "label": {"name": label}, "issue": {"number": number}, "sender": sender(login)}


def status_event(login: str, node_id: str = CARD, content_type: str = "Issue") -> Dict[str, JsonValue]:
    """Return the ``repository_dispatch`` event that relays a project card change."""
    item: Dict[str, JsonValue] = {"node_id": node_id, "content_type": content_type}
    return {"action": "projects_v2_item", "client_payload": {"projects_v2_item": item, "sender": sender(login)}}


def run_guard(
    tmp_path: Path,
    board: Dict[str, JsonValue],
    event_name: str,
    event: Dict[str, JsonValue],
    env: Optional[Dict[str, str]] = None,
) -> Guarding:
    """Run ``approval_guard.py`` with the stand-in gh over ``board``, and return what it left."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    gh = bin_dir / "gh"
    gh.write_text(FAKE_GH, encoding="utf-8")
    gh.chmod(0o755)
    (bin_dir / "world.json").write_text(json.dumps(board), encoding="utf-8")
    (bin_dir / "calls.jsonl").write_text("", encoding="utf-8")
    event_file = tmp_path / "event.json"
    event_file.write_text(json.dumps(event), encoding="utf-8")
    script = Path(__file__).resolve().parents[3] / ".github" / "scripts" / "agents" / "approval_guard.py"
    base = {k: v for k, v in os.environ.items() if k not in ("GITHUB_STEP_SUMMARY", "GH_TOKEN", "PROJECT_TOKEN")}
    base.update({"PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "GH_TOKEN": GITHUB_TOKEN})
    base["PROJECT_TOKEN"] = PROJECT_TOKEN
    base.update(env or {})
    command = [sys.executable, str(script), "--repo", REPO, "--event-name", event_name, "--event-path", str(event_file)]
    result = subprocess.run(command, env=base, capture_output=True, text=True, check=False)
    after = cast(Dict[str, JsonValue], json.loads((bin_dir / "world.json").read_text(encoding="utf-8")))
    lines = (bin_dir / "calls.jsonl").read_text(encoding="utf-8").splitlines()
    return Guarding(result, after, [cast(Dict[str, JsonValue], json.loads(line)) for line in lines])
