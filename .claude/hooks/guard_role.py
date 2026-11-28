#!/usr/bin/env python3
"""The PreToolUse hook of the CI mode: each agent role holds only its rights (BR-F25-05, D435, E-F25-20, UC-F25-31).

In the CI mode (``ERP_HARNESS_MODE=ci``) the role of the agent is the record of ``.claude/roles.json`` whose
``agents`` hold the payload's ``agent_type``, else the one named by ``ERP_AGENT_ROLE`` (E-F25-20). A missing or unknown
role, or an unreadable roles file, refuses the call. In this order, the hook then refuses:

1. for every role, a command that merges, marks a pull request ready, moves a project card, removes the
   ``needs-maintainer-approval`` label, deploys or starts a workflow or a release (BR-F25-05, D437);
2. a tool the role's record does not list (D435, UC-F25-31);
3. a file change by a role that does not write (the Code Reviewer, E-F25-20);
4. for a role with a ``bash`` list, a command that does not start with a listed prefix, or that redirects or tees its
   output.

Without the CI mode it prints nothing, so the local harness is unchanged. It always exits 0, and prints either
nothing or a ``deny`` decision.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

HEREDOC = re.compile(r"(?<!<)<<-?(?!<)\s*['\"]?(\w+)['\"]?")
CONTINUATION = re.compile(r"\\\n")
SEPARATORS = ";&|\n"
ASSIGNMENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
APPROVAL_LABEL = "needs-maintainer-approval"
FILE_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
SHELLS = ("sh", "bash", "zsh", "dash")
SUBSTITUTIONS = ("$(", "`", "<(", ">(")
GRAPHQL_REFUSED = ("mergePullRequest", "markPullRequestReadyForReview", "enablePullRequestAutoMerge")
WRAPPERS = ("env", "command", "nohup", "timeout", "nice", "xargs")
WRAPPER_VALUE_OPTIONS: Dict[str, Set[str]] = {
    "env": {"-u", "-C", "-S"},
    "timeout": {"-s", "-k", "--signal", "--kill-after"},
    "nice": {"-n", "--adjustment"},
    "xargs": {"-n", "-I", "-P", "-L", "-d", "-E", "-s", "-a"},
}
DEPLOY_VERBS: Dict[str, Set[str]] = {
    "kubectl": {"apply", "create", "delete", "patch", "replace", "edit", "scale", "rollout", "set"},
    "helm": {"install", "upgrade", "uninstall", "rollback"},
    "terraform": {"apply", "destroy"},
}
GH_REFUSED: Dict[Tuple[str, str], str] = {
    ("pr", "merge"): "merge a pull request",
    ("pr", "ready"): "mark a pull request ready for review",
    ("project", "item-edit"): "move a card of the project board",
    ("workflow", "run"): "start a workflow",
    ("release", "create"): "create a release",
}
BR_SUFFIX = "BR-F25-05: an agent never merges, marks a pull request ready, removes the approval label or deploys."


def logical(command: str) -> str:
    """Return the command as the shell reads its lines: heredoc bodies, comment lines and ``\\`` line ends removed."""
    lines: List[str] = []
    ending = ""
    for line in command.splitlines():
        if ending:
            if line.strip() == ending:
                ending = ""
            continue
        heredoc = HEREDOC.search(line)
        if heredoc:
            ending = heredoc.group(1)
        if not line.lstrip().startswith("#"):
            lines.append(line)
    return CONTINUATION.sub("", "\n".join(lines))


def segments_of(command: str) -> Optional[List[List[str]]]:
    """Return the simple commands of a command line as lists of words, or None when it cannot be read.

    Commands are split on new lines, ``&&``, ``||``, ``;``, ``|`` and ``&``. An unbalanced quote makes it unreadable.
    """
    lexer = shlex.shlex(logical(command), posix=True, punctuation_chars=SEPARATORS + "<>")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.commenters = ""
    try:
        tokens = list(lexer)
    except ValueError:
        return None
    segments: List[List[str]] = []
    words: List[str] = []
    for token in tokens + ["\n"]:
        if not (set(token) <= set(SEPARATORS)):
            words.append(token)
            continue
        if words:
            segments.append(words)
        words = []
    return segments


def command_words(words: List[str]) -> List[str]:
    """Return the words of a simple command without its leading ``NAME=value`` assignments, its program by name."""
    rest = list(words)
    for _ in range(10):
        index = 0
        while index < len(rest) and ASSIGNMENT.match(rest[index]):
            index += 1
        rest = rest[index:]
        if not rest:
            return rest
        rest = [os.path.basename(rest[0]), *rest[1:]]
        if rest[0] not in WRAPPERS:
            return rest
        rest = after_wrapper(rest)
    return rest


def without_assignments(words: List[str]) -> List[str]:
    """Return the words of a simple command without its leading ``NAME=value`` assignments, nothing else removed."""
    index = 0
    while index < len(words) and ASSIGNMENT.match(words[index]):
        index += 1
    return words[index:]


def after_wrapper(words: List[str]) -> List[str]:
    """Return the words of a wrapper command (``env``, ``timeout``...) that follow its own options and duration."""
    wrapper = words[0]
    valued = WRAPPER_VALUE_OPTIONS.get(wrapper, set())
    index = 1
    while index < len(words) and (words[index].startswith("-") or ASSIGNMENT.match(words[index])):
        index += 2 if words[index] in valued else 1
    if wrapper == "timeout" and index < len(words):
        index += 1
    return words[index:]


def positionals(words: List[str]) -> List[str]:
    """Return the words after the program that are not options, skipping the value of ``-C`` and ``-c``."""
    found: List[str] = []
    skip = False
    for word in words[1:]:
        if skip:
            skip = False
        elif word in ("-C", "-c"):
            skip = True
        elif not word.startswith("-"):
            found.append(word)
    return found


def removed_labels(words: List[str]) -> Set[str]:
    """Return the labels a ``--remove-label`` option of the command names, comma lists split."""
    labels: Set[str] = set()
    for index, word in enumerate(words):
        value = ""
        if word == "--remove-label" and index + 1 < len(words):
            value = words[index + 1]
        elif word.startswith("--remove-label="):
            value = word.split("=", 1)[1]
        labels.update(part.strip() for part in value.split(","))
    return labels


def refused_gh(words: List[str]) -> str:
    """Return what a ``gh`` command does that BR-F25-05 refuses, or an empty string."""
    names = positionals(words)
    pair = (names[0], names[1]) if len(names) >= 2 else ("", "")
    if pair in GH_REFUSED:
        return GH_REFUSED[pair]
    if pair in (("issue", "edit"), ("pr", "edit")) and APPROVAL_LABEL in removed_labels(words):
        return "remove the approval label"
    if pair == ("label", "delete") and len(names) >= 3 and names[2] == APPROVAL_LABEL:
        return "delete the approval label"
    if pair == ("pr", "create") and not any(word in ("--draft", "-d") or word.startswith("--draft=") for word in words):
        return "open a pull request that is not a draft"
    if names[:1] == ["api"]:
        if any(word.split("?", 1)[0].rstrip("/").endswith("/merge") for word in names[1:]):
            return "merge a pull request"
        if any(name in word for word in words for name in GRAPHQL_REFUSED):
            return "merge a pull request or mark it ready for review"
        deleting = any(word.upper() in ("DELETE", "-XDELETE", "--METHOD=DELETE") for word in words)
        if deleting and any(f"labels/{APPROVAL_LABEL}" in word for word in words):
            return "remove the approval label"
    return ""


def refused_command(words: List[str], depth: int = 0) -> str:
    """Return what a simple command does that BR-F25-05 refuses, or an empty string."""
    words = command_words(words)
    if not words:
        return ""
    program = words[0]
    if program == "gh":
        return refused_gh(words)
    if program == "git" and positionals(words)[:1] == ["merge"]:
        return "merge a branch"
    if program in DEPLOY_VERBS and any(word in DEPLOY_VERBS[program] for word in words[1:]):
        return f"change a deployment with {program}"
    if program == "eval" and depth < 3:
        for segment in segments_of(" ".join(words[1:])) or []:
            found = refused_command(segment, depth + 1)
            if found:
                return found
    if program in SHELLS and "-c" in words[1:-1] and depth < 3:
        for segment in segments_of(words[words.index("-c") + 1]) or []:
            found = refused_command(segment, depth + 1)
            if found:
                return found
    return ""


def writes_output(words: List[str]) -> bool:
    """Tell whether a simple command redirects its output, tees it or has an ``--output`` option."""
    for word in words:
        if word == "tee" or word.startswith("--output") or (set(word) <= set(SEPARATORS + "<>") and ">" in word):
            return True
    return False


def starts_with_prefix(words: List[str], prefixes: List[str]) -> bool:
    """Tell whether a simple command starts with the words of one of the listed prefixes."""
    return any(words[: len(prefix.split())] == prefix.split() for prefix in prefixes)


def decide_bash(command: str, role: Dict[str, object]) -> str:
    """Return the reason BR-F25-05 refuses a Bash command, or an empty string."""
    name = str(role.get("name"))
    segments = segments_of(command)
    if segments is None:
        return f"The Bash command cannot be read, so it is refused. {BR_SUFFIX}"
    for words in segments:
        found = refused_command(words)
        if found:
            return f"Role {name} cannot {found}. {BR_SUFFIX}"
    return ""


def find_role(payload: Dict[str, object], roles_path: Path) -> Optional[Dict[str, object]]:
    """Return the role of the payload's agent type, else the one named by ``ERP_AGENT_ROLE``, or None."""
    roles: List[Dict[str, object]] = json.loads(roles_path.read_text(encoding="utf-8"))["roles"]
    agent_type = payload.get("agent_type")
    wanted = os.environ.get("ERP_AGENT_ROLE")
    for role in roles:
        agents = role.get("agents")
        if agent_type and isinstance(agents, list) and agent_type in agents:
            return role
    for role in roles:
        if wanted and role.get("name") == wanted:
            return role
    return None


def decide(payload: Dict[str, object], roles_path: Path) -> str:
    """Return the reason a tool call is refused, or an empty string to let it run."""
    try:
        role = find_role(payload, roles_path)
    except (OSError, ValueError, KeyError, TypeError):
        return (
            "The roles file .claude/roles.json cannot be read, so the call is refused. "
            "Fix it and set ERP_AGENT_ROLE to a role of E-F25-20."
        )
    if role is None:
        return (
            "No role is known for this agent, so the call is refused. "
            "Set ERP_AGENT_ROLE to the name of a role of E-F25-20."
        )
    name = str(role.get("name"))
    tool = str(payload.get("tool_name", ""))
    tool_input = payload.get("tool_input")
    command = str(tool_input.get("command", "")) if isinstance(tool_input, dict) else ""
    if tool == "Bash":
        reason = decide_bash(command, role)
        if reason:
            return reason
    tools = role.get("tools")
    if not isinstance(tools, list) or tool not in tools:
        return f"Role {name} has no tool {tool}, so the call is refused (E-F25-20, D435)."
    if tool in FILE_TOOLS and not role.get("writes"):
        return f"Role {name} cannot change a file, so the call is refused (E-F25-20)."
    prefixes = role.get("bash")
    if tool == "Bash" and isinstance(prefixes, list):
        listed = [str(prefix) for prefix in prefixes]
        if any(marker in command for marker in SUBSTITUTIONS):
            return (
                f"Role {name} may only run commands that start with one of {', '.join(listed)}, "
                "with no command or process substitution (E-F25-20, UC-F25-31)."
            )
        for words in segments_of(command) or []:
            simple = without_assignments(words)
            wrapped = bool(simple) and (os.path.basename(simple[0]) in WRAPPERS or simple[0] == "eval")
            if wrapped or not starts_with_prefix(simple, listed) or writes_output(simple):
                return (
                    f"Role {name} may only run commands that start with one of {', '.join(listed)}, "
                    "and none that writes (E-F25-20, UC-F25-31)."
                )
    return ""


def main() -> int:
    """Read the payload, and print a ``deny`` decision when the role does not allow the call."""
    if os.environ.get("ERP_HARNESS_MODE") != "ci":
        return 0
    payload: Dict[str, object] = json.loads(sys.stdin.read() or "{}")
    reason = decide(payload, Path(__file__).resolve().parents[1] / "roles.json")
    if reason:
        output = {
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": reason,
            }
        }
        print(json.dumps(output))
    return 0


if __name__ == "__main__":
    sys.exit(main())
