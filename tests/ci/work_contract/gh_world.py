#!/usr/bin/env python3
# A stand-in for gh over one issue kept in the JSON file named by GH_WORLD: its labels, project items and comments,
# the collaborators' permissions and the statuses of each commit. It records each call in GH_CALLS, and each comment
# and status written, in the world itself, so that a later command of the same test reads what an earlier one wrote.
from __future__ import annotations

import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path

world_path = Path(os.environ["GH_WORLD"])
world = json.loads(world_path.read_text(encoding="utf-8"))
args = sys.argv[1:]
with Path(os.environ["GH_CALLS"]).open("a", encoding="utf-8") as log:
    log.write(json.dumps(args) + "\n")


def save() -> None:
    world_path.write_text(json.dumps(world), encoding="utf-8")


def option(name: str) -> str:
    return args[args.index(name) + 1]


def fields() -> dict:
    found = {}
    for index, flag in enumerate(args[:-1]):
        value = args[index + 1]
        if flag in ("-f", "-F") and "=" in value:
            key, _, raw = value.partition("=")
            found[key] = raw
    return found


def now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


path = next((a for a in args if a.startswith("repos/")), "")
parts = path.split("/")
if args[:2] == ["issue", "view"]:
    print(json.dumps(world["issue"]))
elif args[:2] == ["issue", "comment"]:
    body = Path(option("--body-file")).read_text(encoding="utf-8")
    comment = {"author": {"login": world["bot"]}, "body": body, "createdAt": now()}
    world["issue"]["comments"].append(comment)
    world["posted"].append(body)
    save()
elif args[0] == "api" and parts[-1] == "permission":
    role = world["permissions"].get(parts[4], "read")
    print(json.dumps({"role_name": role}))
elif args[0] == "api" and "-X" in args and "POST" in args and parts[-2] == "statuses":
    written = fields()
    written["sha"] = parts[-1]
    world["status_writes"].append(written)
    entry = {
        "context": written["context"],
        "state": written["state"],
        "description": written.get("description", ""),
        "creator": {"login": world["bot"]},
    }
    world["statuses"].setdefault(parts[-1], []).append(entry)
    save()
    print(json.dumps(entry))
elif args[0] == "api" and parts[-1] == "statuses":
    print(json.dumps(world["statuses"].get(parts[-2], [])))
else:
    print("unexpected gh call: " + " ".join(args), file=sys.stderr)
    sys.exit(2)
