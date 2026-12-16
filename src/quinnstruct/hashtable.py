"""A hash table that resolves collisions with linked lists."""

from __future__ import annotations

from collections.abc import Hashable, Iterator
from dataclasses import dataclass
from typing import Any, Generic, TypeVar

from ._compat import NotFoundError, warn_deprecated
from .linklist import LinkList

V = TypeVar("V")


@dataclass
class _Entry(Generic[V]):
    name: Hashable
    value: V


def _same_name(entry: _Entry[Any], target: Any) -> bool:
    return bool(entry.name == target)


class HashTable(Generic[V]):
    """A fixed-size hash table; each bucket is a :class:`LinkList`.

    Average O(1) for ``add``, ``get`` and ``delete``; O(n) when many keys
    land in one bucket. The string hash is deliberately simple (the sum of
    the character codes), so collisions are easy to make and study: "spam"
    and "maps" share a bucket.
    """

    def __init__(self, size: int = 1024) -> None:
        if size < 1:
            raise ValueError(f"size must be at least 1, got {size}")
        self._buckets: list[LinkList[_Entry[V]] | None] = [None] * size
        self._count = 0

    # -- hashing ----------------------------------------------------------

    @staticmethod
    def _make_hash(name: Hashable) -> int:
        if isinstance(name, str):
            return sum(ord(char) for char in name) * 599
        return hash(name)

    def _bucket_index(self, name: Hashable) -> int:
        return self._make_hash(name) % len(self._buckets)

    def _bucket(self, name: Hashable) -> LinkList[_Entry[V]] | None:
        return self._buckets[self._bucket_index(name)]

    # -- Python protocols -------------------------------------------------

    def __len__(self) -> int:
        return self._count

    def __contains__(self, name: object) -> bool:
        return isinstance(name, Hashable) and self.contains(name)

    def __getitem__(self, name: Hashable) -> V:
        return self.get(name)

    def __setitem__(self, name: Hashable, value: V) -> None:
        if self.contains(name):
            self.update(name, value)
        else:
            self.add(name, value)

    def __delitem__(self, name: Hashable) -> None:
        self.delete(name)

    def __iter__(self) -> Iterator[Hashable]:
        return iter(self.keys())

    def __repr__(self) -> str:
        return f"HashTable({dict(self.items())!r})"

    # -- operations -------------------------------------------------------

    def add(self, name: Hashable, value: V) -> None:
        """Add a new key; ValueError if it is already there."""
        index = self._bucket_index(name)
        bucket = self._buckets[index]
        if bucket is None:
            bucket = self._buckets[index] = LinkList(comparison_func=_same_name)
        elif bucket.includes(name):
            raise ValueError(f"{name!r} is already in the table")
        bucket.insert(_Entry(name, value))
        self._count += 1

    def get(self, name: Hashable) -> V:
        """Return the value for ``name``; NotFoundError if it is missing."""
        bucket = self._bucket(name)
        if bucket is None:
            raise NotFoundError(f"{name!r} not found")
        return bucket.get(name).value

    def contains(self, name: Hashable) -> bool:
        """Return True if ``name`` is a key."""
        bucket = self._bucket(name)
        return bucket is not None and bucket.includes(name)

    def update(self, name: Hashable, value: V) -> None:
        """Replace the value for an existing key; NotFoundError if missing."""
        bucket = self._bucket(name)
        if bucket is None:
            raise NotFoundError(f"{name!r} not found")
        bucket.get(name).value = value

    def delete(self, name: Hashable) -> None:
        """Remove ``name``; NotFoundError if it is missing."""
        bucket = self._bucket(name)
        if bucket is None or not bucket.remove(name):
            raise NotFoundError(f"{name!r} not found")
        self._count -= 1

    def items(self) -> list[tuple[Hashable, V]]:
        """Return every ``(key, value)`` pair, in bucket order."""
        return [
            (entry.name, entry.value)
            for bucket in self._buckets
            if bucket is not None
            for entry in bucket
        ]

    def keys(self) -> list[Hashable]:
        """Return every key, in bucket order."""
        return [name for name, _ in self.items()]

    def values(self) -> list[V]:
        """Return every value, in bucket order."""
        return [value for _, value in self.items()]

    def export_keys(self) -> list[dict[str, Any]]:
        """Deprecated since 1.0: use :meth:`items`.

        Keeps the 0.x return value, a list of ``{'name': ..., 'value': ...}``.
        """
        warn_deprecated("HashTable.export_keys()", "items()")
        return [{"name": name, "value": value} for name, value in self.items()]
