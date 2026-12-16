"""A binary tree and a binary search tree."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from enum import IntEnum
from typing import Any, Generic, TypeVar

from ._compat import deprecated_alias, warn_deprecated

T = TypeVar("T")


class TraverseMethod(IntEnum):
    """The order a traversal visits a node relative to its children."""

    IN_ORDER = 1
    PRE_ORDER = 2
    POST_ORDER = 3


class ComparisonSign(IntEnum):
    """What a :class:`BinarySearchTree` comparison function is asked."""

    LESS = 1
    GREATER = 2
    EQUAL = 3


#: ``comparison_func(a, b, sign)`` answers "is a <sign> b?".
Comparison = Callable[[Any, Any, ComparisonSign], bool]


class Node(Generic[T]):
    """A node of a binary tree."""

    __slots__ = ("left", "right", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.left: Node[T] | None = None
        self.right: Node[T] | None = None

    def __repr__(self) -> str:
        return f"Node({self.value!r})"


class BinaryTree(Generic[T]):
    """A binary tree. Build it by setting ``root`` and each node's children."""

    def __init__(self) -> None:
        self.root: Node[T] | None = None

    def __len__(self) -> int:
        return sum(1 for _ in self)

    def __iter__(self) -> Iterator[T]:
        """Iterate the values in order."""
        return iter(self.to_list(TraverseMethod.IN_ORDER))

    def traverse(self, method: TraverseMethod, action_func: Callable[[Node[T]], object]) -> None:
        """Call ``action_func`` with each node, in the order ``method`` gives.

        Does nothing on an empty tree.
        """

        def visit(node: Node[T] | None) -> None:
            if node is None:
                return
            if method == TraverseMethod.PRE_ORDER:
                action_func(node)
            visit(node.left)
            if method == TraverseMethod.IN_ORDER:
                action_func(node)
            visit(node.right)
            if method == TraverseMethod.POST_ORDER:
                action_func(node)

        visit(self.root)

    def to_list(self, method: TraverseMethod = TraverseMethod.IN_ORDER) -> list[T]:
        """Return the values in the order ``method`` gives."""
        result: list[T] = []
        self.traverse(method, lambda node: result.append(node.value))
        return result

    def max(self) -> T:
        """Return the largest value anywhere in the tree; ValueError if empty."""
        if self.root is None:
            raise ValueError("max() of an empty tree")
        return max(self.to_list())  # type: ignore[type-var]

    returnAsArr = deprecated_alias("to_list", "returnAsArr")

    @staticmethod
    def find_max(tree: BinaryTree[Any] | None) -> tuple[bool, Any]:
        """Deprecated since 1.0: use :meth:`max`.

        Keeps the 0.x return value, ``(found, value)``, with ``-1`` when empty.
        """
        warn_deprecated("BinaryTree.find_max(tree)", "tree.max()")
        if tree is None or tree.root is None:
            return False, -1
        return True, tree.max()


class BinarySearchTree(BinaryTree[T]):
    """A binary search tree. Duplicate values are ignored.

    Pass ``comparison_func`` to order values some other way; the default
    uses ``<``, ``>`` and ``==``.
    """

    def __init__(
        self,
        values: Iterable[T] = (),
        comparison_func: Comparison | None = None,
    ) -> None:
        super().__init__()
        # 0.x took comparison_func as the only positional argument.
        if callable(values) and comparison_func is None:
            comparison_func, values = values, ()
        self.comparison_func: Comparison = comparison_func or self.comparison_func_default
        for value in values:
            self.add(value)

    @staticmethod
    def comparison_func_default(a: Any, b: Any, sign: ComparisonSign) -> bool:
        """The default ordering: ``<``, ``>`` and ``==``."""
        if sign == ComparisonSign.EQUAL:
            return bool(a == b)
        if sign == ComparisonSign.LESS:
            return bool(a < b)
        return bool(a > b)

    def __contains__(self, value: object) -> bool:
        return self.contains(value)

    def add(self, value: T) -> None:
        """Add ``value`` in its sorted place. O(height)."""
        if self.root is None:
            self.root = Node(value)
            return
        node = self.root
        while True:
            if self.comparison_func(node.value, value, ComparisonSign.GREATER):
                if node.left is None:
                    node.left = Node(value)
                    return
                node = node.left
            elif self.comparison_func(node.value, value, ComparisonSign.LESS):
                if node.right is None:
                    node.right = Node(value)
                    return
                node = node.right
            else:
                return  # already present

    def contains(self, value: Any) -> bool:
        """Return True if ``value`` is in the tree. O(height)."""
        node = self.root
        while node is not None:
            if self.comparison_func(node.value, value, ComparisonSign.EQUAL):
                return True
            if self.comparison_func(node.value, value, ComparisonSign.GREATER):
                node = node.left
            else:
                node = node.right
        return False

    def max(self) -> T:
        """Return the largest value: the rightmost node. O(height)."""
        if self.root is None:
            raise ValueError("max() of an empty tree")
        node = self.root
        while node.right is not None:
            node = node.right
        return node.value
