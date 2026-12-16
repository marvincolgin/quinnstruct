"""Shared errors and the helper that keeps 0.x method names working."""

from __future__ import annotations

import warnings
from collections.abc import Callable
from typing import Any


class NotFoundError(KeyError, ValueError):
    """A value or key is not in the structure.

    It subclasses both ``KeyError`` and ``ValueError``: 0.x raised
    ``ValueError`` (or a bare ``Exception``), so code that catches either
    keeps working.
    """

    def __str__(self) -> str:  # KeyError would quote the message
        return str(self.args[0]) if self.args else "not found"


def warn_deprecated(old: str, new: str) -> None:
    """Warn that ``old`` is a 0.x name and ``new`` replaces it."""
    warnings.warn(f"{old} is deprecated; use {new}", DeprecationWarning, stacklevel=3)


def deprecated_alias(new_name: str, old_name: str) -> Callable[..., Any]:
    """Return a method named ``old_name`` that warns and calls ``new_name``."""

    def alias(self: Any, *args: Any, **kwargs: Any) -> Any:
        warn_deprecated(f"{type(self).__name__}.{old_name}()", f"{new_name}()")
        return getattr(self, new_name)(*args, **kwargs)

    alias.__name__ = old_name
    alias.__doc__ = f"Deprecated since 1.0: use :meth:`{new_name}`."
    return alias
