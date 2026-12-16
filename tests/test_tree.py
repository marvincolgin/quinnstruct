import random

import pytest

from quinnstruct import BinarySearchTree, BinaryTree, ComparisonSign, Node, TraverseMethod


@pytest.fixture
def tree() -> BinaryTree[int]:
    n = {i: Node(i) for i in range(1, 10)}
    n[1].left, n[1].right = n[2], n[3]
    n[3].left, n[3].right = n[4], n[5]
    n[2].left = n[6]
    n[6].right = n[7]
    n[7].left, n[7].right = n[8], n[9]
    arbol: BinaryTree[int] = BinaryTree()
    arbol.root = n[1]
    return arbol


def test_pre_order(tree):
    assert tree.to_list(TraverseMethod.PRE_ORDER) == [1, 2, 6, 7, 8, 9, 3, 4, 5]


def test_in_order(tree):
    assert tree.to_list(TraverseMethod.IN_ORDER) == [6, 8, 7, 9, 2, 1, 4, 3, 5]
    assert list(tree) == [6, 8, 7, 9, 2, 1, 4, 3, 5]


def test_post_order(tree):
    assert tree.to_list(TraverseMethod.POST_ORDER) == [8, 9, 7, 6, 2, 4, 5, 3, 1]


def test_max(tree):
    assert tree.max() == 9


def test_empty_tree():
    empty = BinaryTree()
    assert empty.to_list() == []
    assert len(empty) == 0
    with pytest.raises(ValueError):
        empty.max()


def test_bst_add():
    t = BinarySearchTree()
    t.add(50)
    t.add(25)
    t.add(75)
    assert t.root is not None
    assert (t.root.value, t.root.left.value, t.root.right.value) == (50, 25, 75)


def test_bst_contains():
    t = BinarySearchTree([50, 25, 75, 10, 30, 60, 90])
    for v in (50, 25, 75, 10, 30, 60, 90):
        assert t.contains(v) is True
    for v in (0, 26, 55, 150):
        assert t.contains(v) is False


def test_bst_duplicates_ignored():
    t = BinarySearchTree([5, 5, 5])
    assert t.to_list() == [5]


def test_bst_max():
    assert BinarySearchTree([50, 25, 75, 90, 60]).max() == 90


def test_comparison_func_default():
    values = ["1", "11", "111", "2", "22", "222", "3", "33", "333"]
    assert BinarySearchTree(values).to_list() == sorted(values)


def test_comparison_func_userdef():
    def by_int(a, b, sign):
        if sign == ComparisonSign.EQUAL:
            return int(a) == int(b)
        if sign == ComparisonSign.LESS:
            return int(a) < int(b)
        return int(a) > int(b)

    values = ["1", "11", "111", "2", "22", "222", "3", "33", "333"]
    t = BinarySearchTree(values, comparison_func=by_int)
    assert t.to_list() == ["1", "2", "3", "11", "22", "33", "111", "222", "333"]
    assert t.contains("033")


def test_add_random():
    values = random.sample(range(1, 201), 50)
    t = BinarySearchTree(values)
    assert t.to_list() == sorted(values)
    assert all(t.contains(v) for v in values)
