"""One test per bug found in QuinnStruct 0.3, the last 2019 release.

These tests call only methods that exist in both 0.3 and 1.0, so each one
fails against 0.3 because of the bug and nothing else. CI runs the file
against 0.3 from PyPI as well, and expects every test to fail there.
"""

import sys
import warnings

import pytest

from quinnstruct import (
    BinarySearchTree,
    BinaryTree,
    Graph,
    HashTable,
    LinkList,
    Queue,
    Stack,
    TraverseMethod,
)


def test_bst_contains_finds_values_below_the_root():
    # 0.3 dropped the return value of its recursive calls, so contains()
    # returned None for everything except the root. The 2019 tests only
    # checked the root, and None is falsy, so "not contains" passed too.
    t = BinarySearchTree()
    for v in (5, 3, 8, 1):
        t.add(v)
    assert t.contains(1) is True


def test_recursive_depth_first_survives_a_cycle():
    # 0.3 never recorded what it had visited: any cycle recursed forever.
    # The 2019 test had its cyclic graph commented out.
    g = Graph()
    a, b = g.add_vertex("a"), g.add_vertex("b")
    g.add_edge(a, b)
    g.add_edge(b, a)
    calls: list[object] = []
    limit = sys.getrecursionlimit()
    sys.setrecursionlimit(200)
    try:
        g.depth_first_recursive(a, calls.append)
    finally:
        sys.setrecursionlimit(limit)
    assert len(calls) == 2


def test_depth_first_visits_each_vertex_once():
    # 0.3 marked a vertex visited when it was popped, not when it was
    # pushed, so a vertex that two paths reach was visited twice.
    g = Graph()
    a, b, c = (g.add_vertex(x) for x in "abc")
    g.add_edge(a, b)
    g.add_edge(a, c)
    g.add_edge(c, b)
    calls: list[object] = []
    g.depth_first(a, calls.append)
    assert len(calls) == 3


def test_breadth_first_visits_each_vertex_once():
    # Same bug in breadth_first: in a diamond, the far corner came twice.
    g = Graph()
    a, b, c, d = (g.add_vertex(x) for x in "abcd")
    for start, end in [(a, b), (a, c), (b, d), (c, d)]:
        g.add_edge(start, end)
    calls: list[object] = []
    g.breadth_first(a, calls.append)
    assert len(calls) == 4


def test_bad_root_raises_a_real_error():
    # 0.3 raised EValueError, a name that did not exist, so NameError.
    with pytest.raises((TypeError, ValueError)):
        Graph().depth_first(None, print)  # type: ignore[arg-type]


def test_vertex_str():
    # 0.3's __str__ returned a tuple, so str(vertex) raised TypeError.
    assert str(Graph().add_vertex("a")) == "a"


def test_to_str_with_non_string_values():
    # 0.3 joined values with +, which needs strings; its own TODO said so.
    ll = LinkList()
    for v in (3, 2, 1):
        ll.insert(v)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        assert ll.toStr() == "1,2,3"


def test_empty_stack_pop_raises():
    # 0.3 returned '' from an empty stack, which looks like a pushed ''.
    with pytest.raises(IndexError):
        Stack().pop()


def test_queue_dequeue_takes_from_the_front():
    # 0.3's dequeue(value) removed a matching value from anywhere.
    q = Queue()
    q.enqueue("first")
    q.enqueue("second")
    assert q.dequeue() == "first"


def test_traversing_an_empty_tree():
    # 0.3 raised AttributeError on an empty tree.
    seen: list[object] = []
    BinaryTree().traverse(TraverseMethod.IN_ORDER, seen.append)
    assert seen == []


def test_deleting_a_missing_key_raises():
    # 0.3 did nothing, silently.
    with pytest.raises(KeyError):
        HashTable().delete("nope")
