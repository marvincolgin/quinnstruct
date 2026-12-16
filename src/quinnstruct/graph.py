"""A directed, weighted graph."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable, Iterator
from typing import Any, Generic, TypeVar

T = TypeVar("T")

#: Called with each :class:`Vertex` in visiting order.
Visit = Callable[["Vertex[Any]"], object]


class Vertex(Generic[T]):
    """A node in a :class:`Graph`. ``neighbors`` holds its outgoing edges."""

    __slots__ = ("neighbors", "value")

    def __init__(self, value: T) -> None:
        self.value = value
        self.neighbors: list[Edge[T]] = []

    def __repr__(self) -> str:
        return f"Vertex({self.value!r})"

    def __str__(self) -> str:
        return str(self.value)


class Edge(Generic[T]):
    """An edge to ``vertex`` with a ``weight``."""

    __slots__ = ("vertex", "weight")

    def __init__(self, vertex: Vertex[T], weight: float = 0) -> None:
        self.vertex = vertex
        self.weight = weight

    def __repr__(self) -> str:
        return f"Edge({self.vertex!r}, weight={self.weight!r})"


class Graph(Generic[T]):
    """A directed graph. For an undirected edge, add it both ways.

    Traversals return the vertices in the order they were visited, visit
    each reachable vertex exactly once, and are safe on graphs with cycles.
    """

    def __init__(self) -> None:
        self._vertexes: list[Vertex[T]] = []
        self._members: set[int] = set()

    def __len__(self) -> int:
        return len(self._vertexes)

    def __iter__(self) -> Iterator[Vertex[T]]:
        return iter(self._vertexes)

    def __contains__(self, vertex: object) -> bool:
        return id(vertex) in self._members

    def __repr__(self) -> str:
        return f"Graph({[v.value for v in self._vertexes]!r})"

    def _require(self, vertex: Any) -> None:
        if not isinstance(vertex, Vertex):
            raise TypeError(f"expected a Vertex, got {type(vertex).__name__}")
        if vertex not in self:
            raise ValueError(f"{vertex!r} is not in this graph")

    def add_vertex(self, value: T) -> Vertex[T]:
        """Add a vertex holding ``value`` and return it."""
        vertex = Vertex(value)
        self._vertexes.append(vertex)
        self._members.add(id(vertex))
        return vertex

    def add_edge(self, start: Vertex[T], end: Vertex[T], weight: float = 0) -> Edge[T]:
        """Add an edge from ``start`` to ``end``; both must be in this graph."""
        self._require(start)
        self._require(end)
        edge = Edge(end, weight)
        start.neighbors.append(edge)
        return edge

    def get_neighbors(self, vertex: Vertex[T]) -> list[Edge[T]]:
        """Return the edges leaving ``vertex``."""
        self._require(vertex)
        return list(vertex.neighbors)

    def get_vertexes(self) -> list[Vertex[T]]:
        """Return every vertex, in the order added. Empty for an empty graph."""
        return list(self._vertexes)

    def breadth_first(self, root: Vertex[T], action_func: Visit | None = None) -> list[Vertex[T]]:
        """Visit vertices level by level from ``root``."""
        self._require(root)
        order: list[Vertex[T]] = []
        seen = {id(root)}
        pending = deque([root])
        while pending:
            vertex = pending.popleft()
            order.append(vertex)
            if action_func is not None:
                action_func(vertex)
            for edge in vertex.neighbors:
                if id(edge.vertex) not in seen:
                    seen.add(id(edge.vertex))
                    pending.append(edge.vertex)
        return order

    def depth_first(self, root: Vertex[T], action_func: Visit | None = None) -> list[Vertex[T]]:
        """Visit vertices depth-first from ``root``, with an explicit stack.

        Gives the same order as :meth:`depth_first_recursive`, without the
        recursion limit.
        """
        self._require(root)
        order: list[Vertex[T]] = []
        seen: set[int] = set()
        stack = [root]
        while stack:
            vertex = stack.pop()
            if id(vertex) in seen:
                continue
            seen.add(id(vertex))
            order.append(vertex)
            if action_func is not None:
                action_func(vertex)
            # Push in reverse so the first neighbor is visited first.
            stack.extend(
                edge.vertex for edge in reversed(vertex.neighbors) if id(edge.vertex) not in seen
            )
        return order

    def depth_first_recursive(
        self, root: Vertex[T], action_func: Visit | None = None
    ) -> list[Vertex[T]]:
        """Visit vertices depth-first from ``root``, recursively.

        Deep graphs can hit Python's recursion limit; prefer
        :meth:`depth_first` for those.
        """
        self._require(root)
        order: list[Vertex[T]] = []
        seen: set[int] = set()

        def visit(vertex: Vertex[T]) -> None:
            if id(vertex) in seen:
                return
            seen.add(id(vertex))
            order.append(vertex)
            if action_func is not None:
                action_func(vertex)
            for edge in vertex.neighbors:
                visit(edge.vertex)

        visit(root)
        return order
