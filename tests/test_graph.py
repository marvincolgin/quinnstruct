import pytest

from quinnstruct import Graph, Vertex


def values(vertices):
    return [v.value for v in vertices]


@pytest.fixture
def tree_shaped():
    g = Graph()
    a, b, c, d, e, f, gg, h = (g.add_vertex(x) for x in "abcdefgh")
    for start, end in [(a, b), (a, d), (b, c), (b, gg), (d, f), (d, h), (d, e)]:
        g.add_edge(start, end)
    return g, a


def test_add_single():
    g = Graph()
    blackberry = g.add_vertex("blackberry")
    assert isinstance(blackberry, Vertex)
    assert blackberry.value == "blackberry"
    assert blackberry in g


def test_get_vertexes():
    g = Graph()
    for berry in ("blackberry", "strawberry", "blueberry"):
        g.add_vertex(berry)
    assert values(g.get_vertexes()) == ["blackberry", "strawberry", "blueberry"]
    assert len(g) == 3


def test_empty():
    assert Graph().get_vertexes() == []
    assert len(Graph()) == 0


def test_add_edge():
    g = Graph()
    blackberry = g.add_vertex("blackberry")
    strawberry = g.add_vertex("strawberry")
    edge = g.add_edge(blackberry, strawberry, 15)
    assert blackberry.neighbors == [edge]
    assert edge.vertex is strawberry
    assert edge.weight == 15
    assert strawberry.neighbors == []


def test_add_edge_to_a_stranger_raises():
    g = Graph()
    mine = g.add_vertex("mine")
    theirs = Graph().add_vertex("theirs")
    with pytest.raises(ValueError):
        g.add_edge(mine, theirs)
    with pytest.raises(TypeError):
        g.add_edge(mine, "not a vertex")


def test_get_neighbors():
    g = Graph()
    blackberry = g.add_vertex("blackberry")
    strawberry = g.add_vertex("strawberry")
    blueberry = g.add_vertex("blueberry")
    g.add_edge(blackberry, strawberry, 15)
    g.add_edge(blackberry, blueberry, 12)
    neighbors = g.get_neighbors(blackberry)
    assert [(e.vertex.value, e.weight) for e in neighbors] == [
        ("strawberry", 15),
        ("blueberry", 12),
    ]


def test_self_loop():
    g = Graph()
    blackberry = g.add_vertex("blackberry")
    g.add_edge(blackberry, blackberry)
    assert g.get_neighbors(blackberry)[0].vertex is blackberry
    assert values(g.breadth_first(blackberry)) == ["blackberry"]
    assert values(g.depth_first(blackberry)) == ["blackberry"]
    assert values(g.depth_first_recursive(blackberry)) == ["blackberry"]


def test_breadth_first():
    g = Graph()
    blackberry = g.add_vertex("blackberry")
    strawberry = g.add_vertex("strawberry")
    blueberry = g.add_vertex("blueberry")
    g.add_edge(blackberry, strawberry, 15)
    g.add_edge(blackberry, blueberry, 12)
    seen = []
    order = g.breadth_first(blackberry, lambda v: seen.append(v.value))
    assert values(order) == seen == ["blackberry", "strawberry", "blueberry"]


def test_depth_first_both_ways_agree(tree_shaped):
    g, a = tree_shaped
    expected = ["a", "b", "c", "g", "d", "f", "h", "e"]
    assert values(g.depth_first_recursive(a)) == expected
    assert values(g.depth_first(a)) == expected


def test_vertex_str_and_repr():
    v = Graph().add_vertex("x")
    assert str(v) == "x"
    assert repr(v) == "Vertex('x')"
