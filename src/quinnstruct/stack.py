"""A last-in, first-out stack."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

from .linklist import LinkList

T = TypeVar("T")


class Stack(Generic[T]):
    """A LIFO stack on a :class:`LinkList`. ``push`` and ``pop`` are O(1)."""

    def __init__(self, values: Iterable[T] = ()) -> None:
        self._data: LinkList[T] = LinkList()
        for value in values:
            self.push(value)

    def __len__(self) -> int:
        return len(self._data)

    def __bool__(self) -> bool:
        return self._data.head is not None

    def __iter__(self) -> Iterator[T]:
        """Iterate from the top of the stack down."""
        return iter(self._data)

    def __repr__(self) -> str:
        return f"Stack(top={list(self)!r})"

    def count(self) -> int:
        """Return the number of items. Same as ``len(stack)``."""
        return len(self)

    def push(self, value: T) -> None:
        """Put ``value`` on top."""
        self._data.insert(value)

    def pop(self) -> T:
        """Remove and return the top value; IndexError if empty."""
        try:
            return self._data.pop_head()
        except IndexError:
            raise IndexError("pop from an empty stack") from None

    def peek(self) -> T:
        """Return the top value without removing it; IndexError if empty."""
        try:
            return self._data.peek_head()
        except IndexError:
            raise IndexError("peek at an empty stack") from None
