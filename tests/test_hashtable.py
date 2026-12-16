import pytest

from quinnstruct import HashTable, NotFoundError


def test_hash_is_deterministic():
    assert HashTable._make_hash("taco") == HashTable._make_hash("taco")
    assert HashTable._make_hash("taco") != HashTable._make_hash("bell")


def test_add_and_get():
    ht = HashTable()
    ht.add("spam", "eggs")
    assert ht.get("spam") == "eggs"
    assert ht["spam"] == "eggs"


def test_add_duplicate_raises():
    ht = HashTable()
    ht.add("spam", "eggs")
    with pytest.raises(ValueError):
        ht.add("spam", "email")


def test_get_missing():
    with pytest.raises(NotFoundError):
        HashTable().get("spam")


def test_missing_is_still_a_value_error_and_a_key_error():
    with pytest.raises(ValueError):
        HashTable().get("spam")
    with pytest.raises(KeyError):
        HashTable()["spam"]


def test_delete():
    ht = HashTable()
    ht.add("spam", "eggs")
    ht.delete("spam")
    assert "spam" not in ht
    with pytest.raises(NotFoundError):
        ht.get("spam")


def test_update():
    ht = HashTable()
    ht.add("spam", "eggs")
    ht.update("spam", "email")
    assert ht.get("spam") == "email"


def test_setitem_adds_or_updates():
    ht = HashTable()
    ht["spam"] = 1
    ht["spam"] = 2
    assert ht["spam"] == 2
    assert len(ht) == 1


def test_contains():
    ht = HashTable()
    ht.add("spam", "eggs")
    assert ht.contains("spam")
    assert not HashTable().contains("spam")


def test_bucket_index_in_range():
    ht = HashTable(size=7)
    assert 0 <= ht._bucket_index("eggs") < 7


def test_collision():
    ht = HashTable()
    assert ht._bucket_index("spam") == ht._bucket_index("maps")
    ht.add("spam", "spammy stuff")
    ht.add("maps", "mappy stuff")
    assert ht.get("spam") == "spammy stuff"
    assert ht.get("maps") == "mappy stuff"
    ht.delete("spam")
    assert ht.get("maps") == "mappy stuff"


def test_items_keys_values():
    ht = HashTable()
    for x in range(10):
        ht.add(str(x), x)
    assert sorted(ht.items()) == [(str(x), x) for x in range(10)]
    assert sorted(ht.keys()) == [str(x) for x in range(10)]
    assert sorted(ht.values()) == list(range(10))
    assert len(ht) == 10


def test_non_string_keys():
    ht = HashTable()
    ht[(1, 2)] = "tuple"
    ht[42] = "int"
    assert ht[(1, 2)] == "tuple"
    assert ht[42] == "int"


def test_size_must_be_positive():
    with pytest.raises(ValueError):
        HashTable(size=0)
