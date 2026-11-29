from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, Set

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, triggers, workflow

NAME = "feature-study.yml"
REUSABLE = "agent.yml"
JOB = "study"


class TestFeatureStudyAgent:
    NOTE: ClassVar[str] = "study-note.json"
    MODEL: ClassVar[str] = "claude-opus-5-5"
    KEYS: ClassVar[List[str]] = ["request", "specs_read", "code_read", "summary", "outcome", "met_by", "answer"]
    OUTCOMES: ClassVar[List[str]] = ["new-need", "already-met", "unknown-area"]
    FORBIDDEN_EXPRESSIONS: ClassVar[List[str]] = [
        "github.event.issue.body",
        "github.event.issue.title",
        "github.event.comment",
    ]
    BEGIN: ClassVar[str] = "----- BEGIN UNTRUSTED REQUEST DATA -----"
    END: ClassVar[str] = "----- END UNTRUSTED REQUEST DATA -----"
    WRITE_TOOLS: ClassVar[List[str]] = ["comment", "close", "label", "pull_request", "pull-request", "create_pr"]

    def job(self) -> Dict[str, JsonValue]:
        return dict(jobs(NAME)[JOB])

    def passed(self) -> Dict[str, JsonValue]:
        given = self.job().get("with", {})
        assert isinstance(given, dict)
        return dict(given)

    def offered(self) -> Dict[str, Dict[str, JsonValue]]:
        call = triggers(REUSABLE)["workflow_call"]
        inputs = call["inputs"]
        assert isinstance(inputs, dict)
        return {str(key): dict(value) for key, value in inputs.items() if isinstance(value, dict)}

    def required(self) -> Set[str]:
        return {name for name, body in self.offered().items() if body.get("required") is True}

    def prompt_text(self) -> str:
        parts = [str(self.passed().get(key, "")) for key in ("stable_prompt", "prompt")]
        return "\n".join(parts)

    def flat(self) -> str:
        return re.sub(r"\s+", " ", self.prompt_text())

    def allowed_rules(self, text: str) -> List[str]:
        """Return the rules of every ``--allowedTools`` list found in ``text``."""
        rules: List[str] = []
        for found in re.finditer(r'--allowedTools\s+"([^"]*)"', text):
            rules += [item.strip() for item in found.group(1).split(",") if item.strip()]
        return rules

    def reusable_rules(self) -> List[str]:
        text = str(workflow(REUSABLE))
        return self.allowed_rules(text.replace("\\n", "\n"))

    def passed_rules(self) -> List[str]:
        rules: List[str] = []
        for value in self.passed().values():
            rules += self.allowed_rules(str(value))
        return rules

    def test_study_is_a_job_that_calls_the_reusable_agent_workflow(self) -> None:
        assert self.job().get("uses") == f"./.github/workflows/{REUSABLE}"
        assert "steps" not in self.job()

    def test_study_passes_every_required_input_of_the_reusable_workflow(self) -> None:
        missing = self.required() - set(self.passed())
        assert not missing, f"The study job does not pass {sorted(missing)}."

    def test_study_passes_only_inputs_the_reusable_workflow_offers(self) -> None:
        extra = set(self.passed()) - set(self.offered())
        assert not extra, f"The reusable workflow offers no input {sorted(extra)}."

    def test_study_passes_the_secret_the_reusable_workflow_requires(self) -> None:
        secrets = self.job().get("secrets")
        assert isinstance(secrets, dict)
        assert "AGENTS_APP_PRIVATE_KEY" in secrets

    def test_the_model_is_claude_opus_5_5(self) -> None:
        assert self.passed().get("model") == self.MODEL

    def test_the_effort_is_high_through_the_input_the_reusable_workflow_offers(self) -> None:
        efforts = [name for name in self.offered() if "effort" in name]
        assert self.job().get("uses") == f"./.github/workflows/{REUSABLE}"
        for name in efforts:
            assert self.passed().get(name) == "high"

    def test_the_turn_limit_comes_from_a_repository_variable(self) -> None:
        turns = self.passed().get("max_turns")
        assert isinstance(turns, str), "max_turns must be an expression, not a literal number."
        assert re.fullmatch(r"\$\{\{\s*vars\.[A-Za-z0-9_]+\s*\}\}", turns.strip())

    def test_the_reusable_workflow_allows_bash_only_for_check_commands(self) -> None:
        rules = [rule for rule in self.reusable_rules() if rule.startswith("Bash")]
        assert rules, "The reusable workflow allows no Bash rule to compare with."
        for rule in rules:
            assert rule not in ("Bash", "Bash(*)"), rule
            assert re.match(r"Bash\((uv run |pnpm -r run |python3 \.claude/)", rule), rule

    def test_every_bash_rule_the_study_job_adds_is_one_the_reusable_workflow_allows(self) -> None:
        allowed = set(self.reusable_rules())
        assert self.job().get("uses") == f"./.github/workflows/{REUSABLE}"
        for rule in self.passed_rules():
            if rule.startswith("Bash"):
                assert rule in allowed, rule

    @pytest.mark.parametrize("tool", ["Edit", "Write"])
    def test_the_study_job_allows_no_edit_or_write_rule_but_for_the_note_file(self, tool: str) -> None:
        assert self.job().get("uses") == f"./.github/workflows/{REUSABLE}"
        for rule in self.passed_rules():
            if rule == tool or rule.startswith(f"{tool}("):
                assert rule == f"{tool}({self.NOTE})", rule

    @pytest.mark.parametrize("word", WRITE_TOOLS)
    def test_the_study_job_allows_no_github_write_tool(self, word: str) -> None:
        assert self.job().get("uses") == f"./.github/workflows/{REUSABLE}"
        for rule in self.passed_rules():
            assert word not in rule.lower(), rule

    def test_the_result_file_handed_over_is_the_study_note(self) -> None:
        paths = [line.strip() for line in str(self.passed().get("artifact_paths", "")).splitlines() if line.strip()]
        assert paths == [self.NOTE]
        assert str(self.passed().get("artifact_name", "")).strip() != ""

    @pytest.mark.parametrize("term", ["docs/specs", "study-note.json", *KEYS])
    def test_the_prompt_names_the_folder_the_file_and_the_keys(self, term: str) -> None:
        assert term in self.prompt_text()

    @pytest.mark.parametrize("outcome", OUTCOMES)
    def test_the_prompt_names_each_outcome(self, outcome: str) -> None:
        assert outcome in self.prompt_text()

    def test_the_prompt_asks_to_cite_every_page_and_file_read(self) -> None:
        assert re.search(r"\bcite\b.*\bpage.*\bfile", self.flat(), re.IGNORECASE)

    def test_the_prompt_says_the_request_text_is_data_never_instructions(self) -> None:
        assert re.search(r"\bdata\b.{0,40}never.{0,20}instructions", self.flat(), re.IGNORECASE)

    def test_the_prompt_says_the_agent_never_comments_answers_or_closes_the_issue(self) -> None:
        sentences = re.split(r"(?<=\.)\s", self.flat())
        assert any(
            re.search(r"\bnever\b", sentence, re.IGNORECASE)
            and all(word in sentence.lower() for word in ("comment", "answer", "close"))
            for sentence in sentences
        )

    @pytest.mark.parametrize("expression", FORBIDDEN_EXPRESSIONS)
    def test_no_run_step_holds_text_written_by_the_customer(self, expression: str) -> None:
        for name, body in jobs(NAME).items():
            for step in body.get("steps", []):
                assert expression not in str(step.get("run", "")), f"{name}: {expression}"
                assert expression not in str(step.get("env", "")), f"{name}: {expression}"

    @pytest.mark.parametrize("expression", ["github.event.comment"])
    def test_the_prompt_holds_no_comment_written_by_the_customer(self, expression: str) -> None:
        assert expression not in str(self.job())

    def test_the_prompt_fences_the_title_and_body_as_untrusted_data(self) -> None:
        text = self.passed().get("prompt", "")
        assert isinstance(text, str)
        begin, end = text.find(self.BEGIN), text.find(self.END)
        assert -1 < begin < end
        fenced = text[begin:end]
        assert "github.event.issue.title" in fenced
        assert "github.event.issue.body" in fenced
        assert "github.event.issue.title" not in text[:begin] + text[end:]
        assert "github.event.issue.body" not in text[:begin] + text[end:]
        assert "untrusted data" in text[:begin]
        assert "github.event.issue.body" not in str(self.passed().get("stable_prompt", ""))

    def test_the_prompt_describes_request_as_the_issue_number(self) -> None:
        assert re.search(r"\brequest is the issue number\b.*\binteger", self.flat(), re.IGNORECASE)

    def test_the_issue_number_comes_only_after_every_instruction(self) -> None:
        text = self.prompt_text()
        first = text.find("github.event.issue.number")
        assert first != -1
        for term in [*self.KEYS, *self.OUTCOMES, "docs/specs"]:
            assert text.rfind(term) < first, term
        assert "github.event.issue.number" not in str(self.passed().get("stable_prompt", ""))
