from __future__ import annotations

from pathlib import Path
from typing import Annotated, NoReturn, Optional

import typer

from qa_orchestrator.paths import QaRoot
from qa_orchestrator.validate.runner import Validation

app = typer.Typer(
    name="qa",
    help="The SimpleERP QA persona fleet (docs/SIMPLEERP-QA-FLEET.md, §12.3).",
    no_args_is_help=True,
    add_completion=False,
)
outbox_app = typer.Typer(help="Feature requests waiting for the support menu (§9.4).", no_args_is_help=True)
ledger_app = typer.Typer(help="The versioned ledger of findings and requests (§10.4.3).", no_args_is_help=True)
app.add_typer(outbox_app, name="outbox")
app.add_typer(ledger_app, name="ledger")

RootOption = Annotated[
    Optional[Path], typer.Option("--root", help="The QA root; found from the working directory by default.")
]


def not_built(command: str, ticket: str) -> NoReturn:
    """Stop a command whose ticket is not built yet (QA-001 allows stubs), with exit code 1.

    Args:
        command (str): The command, such as ``qa run``.
        ticket (str): The ticket that builds it, such as ``QA-032``.

    Raises:
        typer.Exit: Always, with code 1.
    """
    typer.echo(f"{command} is not built yet: ticket {ticket} of docs/SIMPLEERP-QA-FLEET.md §13.2 builds it.", err=True)
    raise typer.Exit(code=1)


@app.command()
def doctor() -> None:
    """Isolation checks (I-01…I-10), egress, contract health, simulator health."""
    not_built("qa doctor", "QA-011")


@app.command()
def validate(
    root: RootOption = None,
    node: Annotated[Optional[str], typer.Option("--node", help="The Node executable for mermaid.parse.")] = None,
) -> None:
    """Schemas, catalogue integrity, traceability, determinism lint, request-text lint, Mermaid in docs."""
    folder = root.resolve() if root else QaRoot().find()
    validation = Validation(folder, node=node)
    issues = validation.run()
    for issue in issues:
        typer.echo(str(issue))
    typer.echo(f"qa validate: {validation.summary()}.", err=True)
    if issues:
        typer.echo(f"qa validate: {len(issues)} problem(s) found.", err=True)
        raise typer.Exit(code=1)
    typer.echo("qa validate: every check passed.", err=True)


@app.command()
def run(
    event: Annotated[Path, typer.Option("--event", help="The milestone event (JSON).")],
    from_step: Annotated[Optional[str], typer.Option("--from-step", help="Resume from this step.")] = None,
    force: Annotated[bool, typer.Option("--force", help="Run again: same run key, next attempt.")] = False,
    dry_run_report: Annotated[bool, typer.Option("--dry-run-report", help="Report to the FileSink only.")] = False,
) -> None:
    """Full milestone run."""
    not_built("qa run", "QA-032")


@app.command()
def research(
    persona: Annotated[Optional[str], typer.Option("--persona", help="The persona to research.")] = None,
    update: Annotated[bool, typer.Option("--update", help="Update an existing dossier.")] = False,
    inventory: Annotated[bool, typer.Option("--inventory", help="Write personas/index.yaml.")] = False,
) -> None:
    """S1 (+ S2) out of band."""
    not_built("qa research", "QA-041" if inventory else "QA-042")


@app.command("approve-dossier")
def approve_dossier(persona: Annotated[str, typer.Option("--persona", help="The persona.")]) -> None:
    """Human gate (§4.7)."""
    not_built("qa approve-dossier", "QA-044")


@app.command("compile")
def compile_scenarios(milestone: Annotated[str, typer.Option("--milestone", help="The milestone, P0 to P12.")]) -> None:
    """S3 only, for development."""
    not_built("qa compile", "QA-052")


@app.command()
def seed(milestone: Annotated[str, typer.Option("--milestone", help="The milestone, P0 to P12.")]) -> None:
    """Build and snapshot the seed."""
    not_built("qa seed", "QA-062")


@app.command()
def explore(
    persona: Annotated[str, typer.Option("--persona", help="The persona.")],
    mission: Annotated[str, typer.Option("--mission", help="The mission, MIS-….")],
) -> None:
    """One persona mission, for development."""
    not_built("qa explore", "QA-072")


@app.command()
def triage(run_id: Annotated[str, typer.Option("--run", help="The run.")]) -> None:
    """S8 again on an existing run."""
    not_built("qa triage", "QA-101")


@app.command()
def report(
    run_id: Annotated[str, typer.Option("--run", help="The run.")],
    dry_run: Annotated[bool, typer.Option("--dry-run", help="Show what would be sent.")] = False,
) -> None:
    """S9 again on an existing run."""
    not_built("qa report", "QA-104")


@outbox_app.command("replay")
def outbox_replay() -> None:
    """Force a replay of waiting feature requests."""
    not_built("qa outbox replay", "QA-093")


@ledger_app.command("sync")
def ledger_sync() -> None:
    """Pull statuses from the sink."""
    not_built("qa ledger sync", "QA-105")


def main() -> None:
    """Run the ``qa`` command."""
    app()
