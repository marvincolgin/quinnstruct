import json

import pytest

from quinnstruct import LinkList, LinkNode, NotFoundError


@pytest.fixture
def ten() -> LinkList[str]:
    ll: LinkList[str] = LinkList()
    for n in range(10):
        ll.insert(str(n))
    return ll


@pytest.fixture
def four() -> LinkList[str]:
    # inserting 1, 3, 2 at the head gives 2,3,1
    ll: LinkList[str] = LinkList()
    for v in ("1", "3", "2"):
        ll.insert(v)
    return ll


def test_class_exists():
    assert LinkList
    assert LinkNode


def test_count(ten):
    assert ten.count() == 10
    assert len(ten) == 10


def test_insert():
    ll = LinkList()
    ll.insert("one")
    assert ll.head is not None and ll.head.value == "one"


def test_insert_many(ten):
    assert list(ten) == ["9", "8", "7", "6", "5", "4", "3", "2", "1", "0"]


def test_includes(ten):
    assert ten.includes("5")
    assert "5" in ten


def test_includes_notfound(ten):
    assert not ten.includes("five")


def test_get(ten):
    assert ten.get("5") == "5"
    with pytest.raises(NotFoundError):
        ten.get("five")


def test_to_json(ten):
    assert json.loads(ten.to_json()) == list(ten)


def test_append():
    ll = LinkList()
    for v in ("2", "3", "1"):
        ll.insert(v)
    ll.append("5")
    assert ll.to_str() == "1,3,2,5"


def test_append_to_empty():
    ll = LinkList()
    ll.append("x")
    assert list(ll) == ["x"]


def test_construct_from_iterable():
    assert list(LinkList([1, 2, 3])) == [1, 2, 3]


def test_remove(ten):
    assert ten.remove("5")
    assert ten.count() == 9
    assert not ten.remove("5")


def test_remove_head(ten):
    assert ten.remove("9")
    assert ten.peek_head() == "8"


def test_peek_head(ten):
    assert ten.peek_head() == "9"


def test_peek_head_empty():
    with pytest.raises(IndexError):
        LinkList().peek_head()


def test_pop_head(ten):
    assert ten.pop_head() == "9"
    assert len(ten) == 9


@pytest.mark.parametrize(
    ("target", "expected"),
    [("3", "2,4,3,1"), ("1", "2,3,4,1"), ("2", "4,2,3,1")],
)
def test_insert_before(four, target, expected):
    assert four.insert_before(target, "4")
    assert four.to_str() == expected


def test_insert_before_missing(four):
    assert not four.insert_before("9", "5")


@pytest.mark.parametrize(
    ("target", "expected"),
    [("3", "2,3,5,1"), ("2", "2,5,3,1"), ("1", "2,3,1,5")],
)
def test_insert_after(four, target, expected):
    assert four.insert_after(target, "5")
    assert four.to_str() == expected


def test_insert_after_missing(four):
    assert not four.insert_after("9", "5")


def test_traverse(ten):
    seen = []
    ten.traverse(seen.append)
    assert seen == list(ten)


def test_kth_from_end():
    ll = LinkList(["1", "3", "8", "2"])
    assert ll.kth_from_end(0) == "2"
    assert ll.kth_from_end(2) == "3"
    assert ll.kth_from_end(3) == "1"
    for bad in (4, 5, -1):
        with pytest.raises(IndexError):
            ll.kth_from_end(bad)


def test_kth_from_end_one():
    assert LinkList(["blah"]).kth_from_end(0) == "blah"


def test_kth_from_end_empty():
    with pytest.raises(IndexError):
        LinkList().kth_from_end(0)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (
            ["apple", "banana", "orange"],
            ["cheerios", "frosted flakes", "wheaties"],
            ["apple", "cheerios", "banana", "frosted flakes", "orange", "wheaties"],
        ),
        (["a"], ["1", "2", "3"], ["a", "1", "2", "3"]),
        (["a", "b", "c"], ["1"], ["a", "1", "b", "c"]),
        ([], ["1", "2"], ["1", "2"]),
        (["a", "b"], [], ["a", "b"]),
        ([], [], []),
    ],
)
def test_merge(a, b, expected):
    list_a, list_b = LinkList(a), LinkList(b)
    assert list_a.merge(list_b) is list_a
    assert list(list_a) == expected
    assert list(list_b) == []


def test_comparison_func():
    ll = LinkList(["Apple", "Banana"], comparison_func=lambda v, t: v.lower() == t.lower())
    assert ll.includes("apple")
    assert ll.get("BANANA") == "Banana"
