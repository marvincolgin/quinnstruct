# QuinnStruct

Classic data structures in plain, typed Python, with no dependencies:

| Structure | Class | Notes |
| --- | --- | --- |
| Singly linked list | `LinkList` | `insert` at the head in O(1), `append`, `remove`, `insert_before`/`insert_after`, `kth_from_end`, `merge` |
| Stack | `Stack` | LIFO; `push`, `pop` and `peek` are O(1) |
| Queue | `Queue` | FIFO; `enqueue` and `dequeue` are O(1) |
| Hash table | `HashTable` | separate chaining with linked lists; `[]`, `in`, `del`, `items()` |
| Binary tree | `BinaryTree` | pre-, in- and post-order traversal |
| Binary search tree | `BinarySearchTree` | pluggable comparison function |
| Graph | `Graph` | directed and weighted; breadth-first and depth-first (iterative and recursive), safe on cycles |

I wrote these in the summer of 2019 at Code Fellows, in the 401 Python course,
and published them to PyPI. Version 1.0 (2026) brings them up to date:
typed, tested on current Python, and with the 2019 bugs fixed. See
[CHANGELOG.md](CHANGELOG.md).

## Install

```sh
pip install QuinnStruct
```

Python 3.11 or later.

## Use

```python
from quinnstruct import BinarySearchTree, Graph, HashTable, Queue

tree = BinarySearchTree([50, 25, 75, 10])
assert 10 in tree
assert tree.to_list() == [10, 25, 50, 75]

q = Queue(["first", "second"])
assert q.dequeue() == "first"

table = HashTable()
table["spam"] = "eggs"
table["maps"] = "lands in the same bucket as spam"
assert table["spam"] == "eggs"

g = Graph()
a, b, c = (g.add_vertex(x) for x in "abc")
g.add_edge(a, b)
g.add_edge(b, c)
g.add_edge(c, a)  # a cycle is fine
assert [v.value for v in g.depth_first(a)] == ["a", "b", "c"]
```

Empty structures raise `IndexError` from `pop`, `peek` and `dequeue`.
A missing key or value raises `quinnstruct.NotFoundError`, which is both a
`KeyError` and a `ValueError`.

## Develop

```sh
uv run pytest        # unit, regression and property tests
uv run mypy          # strict
uv run ruff check
```

`tests/test_regressions_0_3.py` has one test for each bug found in 0.3.
CI also runs that file against 0.3 from PyPI and requires every test in it
to fail there.

## License

MIT. Versions 0.1 to 0.3 were published under GPLv3.
