"""A first-in, first-out queue."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Any, Generic, TypeVar

from .linklist import LinkList, LinkNode

T = TypeVar("T")


class Queue(Generic[T]):
    """A FIFO queue on a :class:`LinkList`.

    It keeps a pointer to the last node, so ``enqueue`` and ``dequeue``
    are both O(1).
    """

    def __init__(self, values: Iterable[T] = ()) -> None:
        self._data: LinkList[T] = LinkList()
        self._tail: LinkNode[T] | None = None
        for value in values:
            self.enqueue(value)

    def __len__(self) -> int:
        return len(self._data)

    def __bool__(self) -> bool:
        return self._data.head is not None

    def __iter__(self) -> Iterator[T]:
        """Iterate from the front of the queue to the back."""
        return iter(self._data)

    def __repr__(self) -> str:
        return f"Queue(front={list(self)!r})"

    def count(self) -> int:
        """Return the number of items. Same as ``len(queue)``."""
        return len(self)

    def to_str(self, sep: str = ",") -> str:
        """Return the values, front first, joined by ``sep``."""
        return self._data.to_str(sep)

    def enqueue(self, value: T) -> None:
        """Add ``value`` at the back."""
        node = LinkNode(value)
        if self._tail is None:
            self._data.head = node
        else:
            self._tail.next = node
        self._tail = node

    def dequeue(self) -> T:
        """Remove and return the front value; IndexError if empty."""
        try:
            value = self._data.pop_head()
        except IndexError:
            raise IndexError("dequeue from an empty queue") from None
        if self._data.head is None:
            self._tail = None
        return value

    def peek(self) -> T:
        """Return the front value without removing it; IndexError if empty."""
        try:
            return self._data.peek_head()
        except IndexError:
            raise IndexError("peek at an empty queue") from None

    def remove(self, value: Any) -> bool:
        """Remove the first item equal to ``value``; return whether one was found.

        This is what 0.x called ``dequeue(value)``. It is O(n).
        """
        if not self._data.remove(value):
            return False
        self._tail = None
        node = self._data.head
        while node is not None:
            self._tail = node
            node = node.next
        return True
