from __future__ import annotations


class SEInvalidMaskingRulesException(Exception):
    """Exception raised when an invalid MaskingRules is provided.

    Notes:
        It subclasses ``Exception`` and not ``ValueError``, so that Pydantic does not wrap it in a
        ``ValidationError``.
    """


class SEMaskingRulesInvalidPersonalDataFields(SEInvalidMaskingRulesException):
    """Exception raised when an invalid ``personal_data_fields`` is provided."""


class SEMaskingRulesInvalidSecretFields(SEInvalidMaskingRulesException):
    """Exception raised when an invalid ``secret_fields`` is provided."""


class SEMaskingRulesInvalidTextPatterns(SEInvalidMaskingRulesException):
    """Exception raised when an invalid ``text_patterns`` is provided."""
