from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import Dict, List, Optional, Tuple

# First-party imports
from erp_models.records.agent.devops_agent.run.run import DevOpsAgentRun
from erp_models.records.agent.evaluation_case import EvaluationCase


class EvaluationSetBuilder:
    """Turn the run records of a period into one evaluation case per past request (UC-F25-19).

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        - Runs are grouped by repository and request number, and read in order of start.
        - For each date and flag, the first run that states it gives it.
        - A request none of whose runs states its kind of work takes the workflow of its first run as its kind.
        - Candidates rejected, spec checks and revision runs are added up over the runs.
        - **A request none of whose runs carries its request time is left out**, as no time can be measured on it.
        - The rejected candidates are known only when a run states whether its first candidate passed or rejected one,
          so that a request without any such fact stays out of the repair cycles.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Initialise the builder.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _group(self, runs: List[DevOpsAgentRun]) -> Dict[Tuple[str, int], List[DevOpsAgentRun]]:
        """Group runs by request, each group in order of start.

        Args:
            runs (List[DevOpsAgentRun]): The runs.

        Returns:
            Dict[Tuple[str, int], List[DevOpsAgentRun]]: The runs of each repository and request.
        """
        groups: Dict[Tuple[str, int], List[DevOpsAgentRun]] = {}
        for run in sorted(runs, key=self._started):
            groups.setdefault((run.repository, run.request), []).append(run)
        self.logger.debug("Grouped %d runs into %d requests.", len(runs), len(groups))
        return groups

    def _started(self, run: DevOpsAgentRun) -> float:
        """Give the sort key of a run.

        Args:
            run (DevOpsAgentRun): The run.

        Returns:
            float: The timestamp of its start.
        """
        return run.started_at.timestamp()

    def _first_flag(self, flags: List[Optional[bool]]) -> Optional[bool]:
        """Give the first flag that is stated.

        Args:
            flags (List[Optional[bool]]): The flags of the runs, in order.

        Returns:
            Optional[bool]: The first flag that is not ``None``, or ``None``.
        """
        return next((flag for flag in flags if flag is not None), None)

    def _case(self, request: int, runs: List[DevOpsAgentRun]) -> Optional[EvaluationCase]:
        """Build the case of one request.

        Args:
            request (int): The request number.
            runs (List[DevOpsAgentRun]): Its runs, in order of start.

        Returns:
            Optional[EvaluationCase]: The case, or ``None`` when no run carries the request time.
        """
        requested_at = next((run.requested_at for run in runs if run.requested_at is not None), None)
        if requested_at is None:
            self.logger.debug("Request %d has no request time and is left out.", request)
            return None
        kind = next((run.work_kind.value for run in runs if run.work_kind is not None), runs[0].workflow)
        first_passed = self._first_flag([run.first_candidate_passed for run in runs])
        rejected_known = first_passed is not None or any(run.candidates_rejected > 0 for run in runs)
        return EvaluationCase(
            request_id=request,
            kind=kind,
            requested_at=requested_at,
            user_ticket_at=next((run.user_ticket_at for run in runs if run.user_ticket_at is not None), None),
            released_at=next((run.released_at for run in runs if run.released_at is not None), None),
            approved_first_time=self._first_flag([run.approved_first_time for run in runs]),
            candidate_commits_rejected=sum(run.candidates_rejected for run in runs) if rejected_known else None,
            first_candidate_passed=first_passed,
            spec_checks_run=sum(run.spec_checks_run for run in runs),
            spec_checks_passed=sum(run.spec_checks_passed for run in runs),
            revision_runs=sum(1 for run in runs if run.revision is True),
        )

    ############################
    # Publicly Exposed Methods #
    ############################

    def build(self, runs: List[DevOpsAgentRun]) -> List[EvaluationCase]:
        """Build one evaluation case per request of the runs.

        Args:
            runs (List[DevOpsAgentRun]): The run records of the period.

        Returns:
            List[EvaluationCase]: The cases, in order of the first run of each request.
        """
        self.logger.info("Start building the evaluation cases of %d runs.", len(runs))
        cases: List[EvaluationCase] = []
        for (_repository, request), group in self._group(runs).items():
            case = self._case(request, group)
            if case is not None:
                cases.append(case)
        self.logger.info("Built %d evaluation cases from %d runs.", len(cases), len(runs))
        return cases
