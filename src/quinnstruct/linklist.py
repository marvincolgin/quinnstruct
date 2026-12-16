"""A singly linked list."""

from __future__ import annotations

import json
from collections.abc import Callable, Iterable, Iterator
from typing import Any, Generic, TypeVar

from ._compat import NotFoundError, deprecated_alias, warn_deprecated

T = TypeVar("T")

#: ``comparison_func(node_value, target)`` returns True when they match.
Comparison = Callable[[Any, Any], bool]


class LinkNode(Generic[T]):
    """One node of a :class:`LinkList`."""

    __slots__ = ("next", "value")

    def __init__(self, value: T, next: LinkNode[T] | None = None) -> None:
        self.value = value
        self.next = next

    def __repr__(self) -> str:
        return f"LinkNode({self.value!r})"


class LinkList(Generic[T]):
    """A singly linked list.

    ``insert`` adds at the head in O(1); ``append`` adds at the tail in O(n).
    Pass ``comparison_func`` to control how ``get``, ``includes``, ``remove``
    and the ``insert_before``/``insert_after`` targets match values.
    """

    def __init__(
        self,
        values: Iterable[T] = (),
        comparison_func: Comparison | None = None,
    ) -> None:
        # 0.x took comparison_func as the only positional argument.
        if callable(values) and comparison_func is None:
            comparison_func, values = values, ()
        self.head: LinkNode[T] | None = None
        self.comparison_func = comparison_func
        for value in values:
            self.append(value)

    # -- Python protocols -------------------------------------------------

    def __iter__(self) -> Iterator[T]:
        node = self.head
        while node is not None:
            yield node.value
            node = node.next

    def __len__(self) -> int:
        return sum(1 for _ in self)

    def __contains__(self, value: object) -> bool:
        return self.includes(value)

    def __repr__(self) -> str:
        return f"LinkList({list(self)!r})"

    # -- matching ---------------------------------------------------------

    def _matches(self, node_value: Any, target: Any) -> bool:
        if self.comparison_func is not None:
            return bool(self.comparison_func(node_value, target))
        return bool(node_value == target)

    def _find(self, target: Any) -> tuple[LinkNode[T] | None, LinkNode[T] | None]:
        """Return ``(previous, node)`` for the first match, or ``(last, None)``."""
        prev, node = None, self.head
        while node is not None:
            if self._matches(node.value, target):
                return prev, node
            prev, node = node, node.next
        return prev, None

    # -- reading ----------------------------------------------------------

    def count(self) -> int:
        """Return the number of nodes. Same as ``len(list)``."""
        return len(self)

    def get(self, value: Any) -> T:
        """Return the first stored value that matches, or raise NotFoundError."""
        _, node = self._find(value)
        if node is None:
            raise NotFoundError(f"{value!r} not found")
        return node.value

    def includes(self, value: Any) -> bool:
        """Return True if any node matches ``value``."""
        return self._find(value)[1] is not None

    def peek_head(self) -> T:
        """Return the head value without removing it; IndexError if empty."""
        if self.head is None:
            raise IndexError("peek at an empty list")
        return self.head.value

    def kth_from_end(self, k: int) -> T:
        """Return the value k places from the end: ``k=0`` is the last node."""
        if k < 0:
            raise IndexError(f"k must be zero or more, got {k}")
        lead = self.head
        for _ in range(k):
            if lead is None:
                break
            lead = lead.next
        if lead is None:
            raise IndexError(f"k={k} is past the start of a list of {len(self)}")
        trail = self.head
        assert trail is not None
        while lead.next is not None:
            lead, trail = lead.next, trail.next
            assert trail is not None
        return trail.value

    def traverse(self, action_func: Callable[[T], object]) -> None:
        """Call ``action_func`` with each value, head to tail."""
        for value in self:
            action_func(value)

    def to_str(self, sep: str = ",") -> str:
        """Return the values joined by ``sep``. Works for any value type."""
        return sep.join(str(value) for value in self)

    def to_json(self) -> str:
        """Return the values as a JSON array."""
        return json.dumps(list(self))

    # -- changing ---------------------------------------------------------

    def insert(self, value: T) -> None:
        """Add ``value`` at the head. O(1)."""
        self.head = LinkNode(value, self.head)

    def append(self, value: T) -> None:
        """Add ``value`` at the tail. O(n)."""
        node = LinkNode(value)
        if self.head is None:
            self.head = node
            return
        tail = self.head
        while tail.next is not None:
            tail = tail.next
        tail.next = node

    def pop_head(self) -> T:
        """Remove and return the head value; IndexError if empty. O(1)."""
        if self.head is None:
            raise IndexError("pop from an empty list")
        node = self.head
        self.head = node.next
        return node.value

    def remove(self, value: Any) -> bool:
        """Remove the first node that matches; return whether one was found."""
        prev, node = self._find(value)
        if node is None:
            return False
        if prev is None:
            self.head = node.next
        else:
            prev.next = node.next
        return True

    def insert_before(self, target: Any, value: T) -> bool:
        """Insert ``value`` before the first node matching ``target``."""
        prev, node = self._find(target)
        if node is None:
            return False
        new = LinkNode(value, node)
        if prev is None:
            self.head = new
        else:
            prev.next = new
        return True

    def insert_after(self, target: Any, value: T) -> bool:
        """Insert ``value`` after the first node matching ``target``."""
        _, node = self._find(target)
        if node is None:
            return False
        node.next = LinkNode(value, node.next)
        return True

    def merge(self, other: LinkList[T]) -> LinkList[T]:
        """Interleave ``other``'s nodes into this list and return this list.

        ``other`` is left empty, because its nodes now belong to this list.
        """
        a, b = self.head, other.head
        if a is None:
            self.head = b
        while a is not None and b is not None:
            a_next, b_next = a.next, b.next
            a.next = b
            b.next = a_next if a_next is not None else b_next
            a, b = a_next, b_next
        other.head = None
        return self

    # -- 0.x names --------------------------------------------------------

    toStr = deprecated_alias("to_str", "toStr")
    toJSON = deprecated_alias("to_json", "toJSON")
    insertBefore = deprecated_alias("insert_before", "insertBefore")
    insertAfter = deprecated_alias("insert_after", "insertAfter")
    kthFromEnd = deprecated_alias("kth_from_end", "kthFromEnd")

    def mergeList(self, list_a: LinkList[T], list_b: LinkList[T]) -> LinkList[T]:
        """Deprecated since 1.0: use ``list_a.merge(list_b)``."""
        warn_deprecated("LinkList.mergeList(a, b)", "a.merge(b)")
        return list_a.merge(list_b)

    def peekHead(self) -> list[Any]:
        """Deprecated since 1.0: use :meth:`peek_head`.

        Keeps the 0.x return value, ``[found, value]``, with ``''`` when empty.
        """
        warn_deprecated("LinkList.peekHead()", "peek_head()")
        return [True, self.head.value] if self.head is not None else [False, ""]
