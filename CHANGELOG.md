# Changelog

## 1.0.0 (2026-12)

The 2019 class code, brought up to date.

### Fixed (each has a test in `tests/test_regressions_0_3.py`)

- `BinarySearchTree.contains` returned `None` for every value except the
  root: the recursive calls dropped their results. It now returns a bool,
  and walks the tree without recursion.
- `Graph.depth_first_recursive` recursed forever on any cycle. It never
  recorded what it had visited.
- `Graph.depth_first` and `Graph.breadth_first` could visit a vertex more
  than once when two paths reached it.
- A bad root raised `NameError` (`EValueError` did not exist). It now raises
  `TypeError`, or `ValueError` for a vertex from another graph.
- `str(vertex)` raised `TypeError`.
- `LinkList.toStr` failed on anything but strings.
- `Stack.pop` on an empty stack returned `''`.
- Traversing an empty `BinaryTree` raised `AttributeError`.
- `HashTable.delete` of a missing key did nothing.

### Changed

- Needs Python 3.11 or later. Fully typed (`py.typed`), checked with
  `mypy --strict`.
- Method names are snake_case: `to_str`, `to_json`, `peek_head`,
  `insert_before`, `insert_after`, `kth_from_end`, `merge`, `to_list`.
  The 0.x names still work and raise `DeprecationWarning`.
- `Stack.pop`, `Stack.peek`, `Queue.peek` and `LinkList.peek_head` return
  the value, and raise `IndexError` when empty. In 0.x, `peek` returned
  `[found, value]`.
- `Queue.dequeue()` removes and returns the front item, in O(1). The 0.x
  `dequeue(value)`, which removed a matching value from anywhere, is now
  `Queue.remove(value)`.
- `Stack.pop` is O(1); it was O(n).
- Missing keys and values raise `NotFoundError`, a subclass of both
  `KeyError` and `ValueError`, so 0.x `except ValueError` still works.
- Graph traversals return the visited vertices in order, and call the
  optional `action_func` with each `Vertex`. In 0.x, `depth_first` passed
  the vertex's value. `depth_first` now visits in the same order as
  `depth_first_recursive`.
- `Graph.get_vertexes()` returns `[]` for an empty graph, not `None`.
- `Graph.add_edge` raises if either vertex is not in the graph; it used to
  do nothing.
- `HashTable` supports `[]`, `in`, `del`, `len()`, `items()`, `keys()` and
  `values()`. `export_keys()` is deprecated in favor of `items()`.
- Licensed MIT. 0.1 to 0.3 shipped under GPLv3, with an MIT classifier.
- Packaging: `pyproject.toml` with hatchling, replacing `setup.py`, the
  Pipfile and `build.sh`. CI on GitHub Actions for Python 3.11 to 3.15.

## 0.3 (2019)

Last release from the Code Fellows course. The repository was left at 0.2.
