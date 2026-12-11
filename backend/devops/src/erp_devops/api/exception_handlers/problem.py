from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# Third-party imports
import yaml
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from pydantic import JsonValue
from starlette.requests import Request
from starlette.responses import JSONResponse

# First-party imports
from erp_devops.service.request.exceptions import (
    SERequestIntakeRefusedError,
    SERequestIntakeSendFailedError,
    SERequestScreenshotUnreadableError,
)
from erp_models.base.exceptions import SEInvalidTextGuardException
from erp_models.ids.exceptions import SEInvalidCompanyIdException
from erp_models.records.request.intake.exceptions import SEInvalidBugOrFeatureRequestException
from erp_models.records.request.screenshot.exceptions import (
    SEInvalidMaskedScreenshotException,
    SEInvalidMaskRegionException,
)
from erp_models.schema.requests.request.intake.exceptions import SEInvalidIntakeSubmissionException


class ProblemHandler:
    """Answer every refused intake request in problem+json, in the D122 pattern.

    Attributes:
        MEDIA_TYPE (ClassVar[str]): The media type of every answer.
        REQUEST_CODE (ClassVar[str]): The code of an invalid request.
        ANSWERS (ClassVar[Dict[type, Tuple[str, int]]]): The code and the status of each error of the service.
        FIELDS (ClassVar[Dict[type, List[str]]]): The fields at fault that the answer of an error of the service names.
        INVALID_REQUESTS (ClassVar[Tuple[type, ...]]): The errors of an invalid request body.
        codes (Dict[str, Dict[str, str]]): The catalogue entries, by code.
        logger (Logger): Logger instance.

    Notes:
        - **No message of an exception reaches a body or a log**: only ``type(error).__name__`` is logged, because a
          message may quote what the customer typed (BR-F25-12).
        - The models of the request raise their own exceptions, which are not ``ValueError``: Pydantic lets them
          through, so they are answered here like a validation error.
        - **A text with the NUL character and an invalid company are answered 422** like any invalid field, through
          the base exceptions of the text guard and of ``CompanyId``, which cover their subclasses.
    """

    MEDIA_TYPE: ClassVar[str] = "application/problem+json"
    REQUEST_CODE: ClassVar[str] = "DEVOPS-REQUEST-01"
    ANSWERS: ClassVar[Dict[type, Tuple[str, int]]] = {
        SERequestIntakeSendFailedError: ("DEVOPS-INTAKE-01", 503),
        SERequestIntakeRefusedError: ("DEVOPS-INTAKE-02", 502),
        SERequestScreenshotUnreadableError: ("DEVOPS-INTAKE-03", 422),
    }
    FIELDS: ClassVar[Dict[type, List[str]]] = {}
    INVALID_REQUESTS: ClassVar[Tuple[type, ...]] = (
        RequestValidationError,
        SEInvalidIntakeSubmissionException,
        SEInvalidMaskedScreenshotException,
        SEInvalidMaskRegionException,
        SEInvalidBugOrFeatureRequestException,
        SEInvalidTextGuardException,
        SEInvalidCompanyIdException,
    )

    def __init__(self, catalog_path: Path, logger: Optional[Logger] = None) -> None:
        """Load the error code catalogue.

        Args:
            catalog_path (Path): The catalogue of the error codes.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        with catalog_path.open(encoding="utf-8") as stream:
            self.codes: Dict[str, Dict[str, str]] = yaml.safe_load(stream)["codes"]
        self.logger.debug("Loaded %d error codes.", len(self.codes))

    ############################
    # Internal Helpers Methods #
    ############################

    def _fields_of(self, error: Exception) -> List[str]:
        """Name the fields an invalid request is about.

        Args:
            error (Exception): The validation error, never quoted.

        Returns:
            List[str]: The names of the fields at fault, none here: a subclass names them for its own models.
        """
        self.logger.debug("Named no field for %s.", type(error).__name__)
        return []

    def _respond(self, code: str, status: int, fields: Optional[List[str]] = None) -> JSONResponse:
        """Build the problem+json answer of one code.

        Args:
            code (str): The code of the error.
            status (int): The HTTP status of the answer.
            fields (Optional[List[str]]): The fields at fault, added to the body only when there are some.

        Returns:
            JSONResponse: The answer, filled from the catalogue, and the fields at fault when there are some.
        """
        entry = self.codes[code]
        self.logger.debug("Built the problem of the code %s with the status %d.", code, status)
        body: Dict[str, JsonValue] = {
            "type": "about:blank",
            "title": entry["title"],
            "status": status,
            "detail": entry["why"],
            "code": code,
            "action": entry["action"],
            "reference": entry["reference"],
        }
        if fields:
            body["fields"] = list(fields)
        return JSONResponse(status_code=status, content=body, media_type=self.MEDIA_TYPE)

    ############################
    # Publicly Exposed Methods #
    ############################

    def register(self, app: FastAPI) -> None:
        """Add the handlers to the application.

        Args:
            app (FastAPI): The application to cover.
        """
        for error_type in self.ANSWERS:
            app.add_exception_handler(error_type, self.handle_service)
        for error_type in self.INVALID_REQUESTS:
            app.add_exception_handler(error_type, self.handle_invalid)
        self.logger.debug("Registered the problem+json handlers.")

    async def handle_service(self, request: Request, error: Exception) -> JSONResponse:
        """Answer an error of the intake service.

        Args:
            request (Request): The failed request, never read.
            error (Exception): The error, of which only the type is logged.

        Returns:
            JSONResponse: The problem of the error.
        """
        code, status = self.ANSWERS[type(error)]
        self.logger.warning("Answered %s with the code %s.", type(error).__name__, code)
        return self._respond(code, status, self.FIELDS.get(type(error)))

    async def handle_invalid(self, request: Request, error: Exception) -> JSONResponse:
        """Answer an invalid request.

        Args:
            request (Request): The failed request, never read.
            error (Exception): The validation error, never quoted.

        Returns:
            JSONResponse: The 422 problem.
        """
        self.logger.info("Answered an invalid request (%s) with the code %s.", type(error).__name__, self.REQUEST_CODE)
        return self._respond(self.REQUEST_CODE, 422, self._fields_of(error))
