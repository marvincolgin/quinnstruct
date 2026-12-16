"""The 0.x camelCase names still work, and warn."""

import pytest

from quinnstruct import BinarySearchTree, BinaryTree, HashTable, LinkList, TraverseMethod


def test_linklist_aliases():
    ll = LinkList(["1", "3", "8", "2"])
    with pytest.deprecated_call():
        assert ll.toStr() == "1,3,8,2"
    with pytest.deprecated_call():
        assert ll.kthFromEnd(0) == "2"
    with pytest.deprecated_call():
        assert ll.insertBefore("3", "x")
    with pytest.deprecated_call():
        assert ll.insertAfter("3", "y")
    with pytest.deprecated_call():
        assert ll.peekHead() == [True, "1"]
    with pytest.deprecated_call():
        assert LinkList().peekHead() == [False, ""]
    with pytest.deprecated_call():
        assert ll.toJSON().startswith("[")


def test_merge_list_alias():
    a, b = LinkList(["a", "b"]), LinkList(["1", "2"])
    with pytest.deprecated_call():
        a.mergeList(a, b)
    assert list(a) == ["a", "1", "b", "2"]


def test_comparison_func_positional_like_0x():
    ll = LinkList(lambda v, t: v == t.upper())
    ll.insert("A")
    assert ll.includes("a")
    t = BinarySearchTree(BinarySearchTree.comparison_func_default)
    t.add(1)
    assert t.contains(1)


def test_tree_aliases():
    t = BinarySearchTree([2, 1, 3])
    with pytest.deprecated_call():
        assert t.returnAsArr(TraverseMethod.IN_ORDER) == [1, 2, 3]
    with pytest.deprecated_call():
        assert BinaryTree.find_max(t) == (True, 3)
    with pytest.deprecated_call():
        assert BinaryTree.find_max(BinaryTree()) == (False, -1)


def test_export_keys_alias():
    ht = HashTable()
    ht.add("spam", "eggs")
    with pytest.deprecated_call():
        assert ht.export_keys() == [{"name": "spam", "value": "eggs"}]
