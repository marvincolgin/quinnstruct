"""Property tests: each structure behaves like the Python built-in it mirrors."""

from collections import deque

from hypothesis import given
from hypothesis import strategies as st

from quinnstruct import BinarySearchTree, HashTable, LinkList, Queue, Stack

ints = st.lists(st.integers(-1000, 1000))


@given(ints)
def test_linklist_append_matches_list(values):
    assert list(LinkList(values)) == values


@given(ints, st.integers(-1000, 1000))
def test_linklist_remove_matches_list(values, target):
    ll, expected = LinkList(values), list(values)
    found = target in expected
    if found:
        expected.remove(target)
    assert ll.remove(target) is found
    assert list(ll) == expected


@given(ints, st.integers(0, 50))
def test_kth_from_end_matches_indexing(values, k):
    ll = LinkList(values)
    if k < len(values):
        assert ll.kth_from_end(k) == values[-1 - k]


@given(ints)
def test_bst_matches_a_sorted_set(values):
    t = BinarySearchTree(values)
    assert t.to_list() == sorted(set(values))
    assert all(t.contains(v) for v in values)
    assert not t.contains(1001)


@given(st.lists(st.tuples(st.booleans(), st.integers())))
def test_stack_matches_list(ops):
    s, model = Stack(), []
    for push, value in ops:
        if push or not model:
            s.push(value)
            model.append(value)
        else:
            assert s.pop() == model.pop()
    assert list(s) == model[::-1]


@given(st.lists(st.tuples(st.booleans(), st.integers())))
def test_queue_matches_deque(ops):
    q, model = Queue(), deque()
    for enqueue, value in ops:
        if enqueue or not model:
            q.enqueue(value)
            model.append(value)
        else:
            assert q.dequeue() == model.popleft()
    assert list(q) == list(model)


@given(st.dictionaries(st.text(max_size=8), st.integers()), st.integers(1, 64))
def test_hashtable_matches_dict(mapping, size):
    ht = HashTable(size=size)
    for k, v in mapping.items():
        ht[k] = v
    assert dict(ht.items()) == mapping
    assert len(ht) == len(mapping)
    for k in list(mapping)[::2]:
        del ht[k]
        del mapping[k]
    assert dict(ht.items()) == mapping
