from __future__ import annotations


class SEAdapterError(Exception):
    """Base class for every error raised while an adapter turns a model into rows or rows into a model."""


class SEAdapterRowsError(SEAdapterError):
    """Raised when the rows do not build a model: a row is missing, foreign, or its path does not fit."""


class SEAdapterValueError(SEAdapterError):
    """Raised when a value no typed row can hold is given, such as NaN, infinity or a key that is not text."""
