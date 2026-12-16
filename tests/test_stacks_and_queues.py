import pytest

from quinnstruct import Queue, Stack


@pytest.fixture
def stack() -> Stack[str]:
    return Stack(["pao de queijo", "pappa sandwich", "banana"])


@pytest.fixture
def queue() -> Queue[str]:
    return Queue(
        ["pao de queijo", "pappa sandwich", "banana", "crackers", "strawberries", "chocolate chips"]
    )


def test_stack_push():
    s = Stack()
    s.push("pao de queijo")
    assert s.peek() == "pao de queijo"


def test_stack_push_lots(stack):
    assert stack.count() == 3
    assert len(stack) == 3


def test_stack_pop(stack):
    assert stack.pop() == "banana"
    assert stack.count() == 2


def test_stack_empty_after_pops(stack):
    while stack:
        stack.pop()
    assert stack.count() == 0


def test_stack_peek(stack):
    assert stack.peek() == "banana"
    assert stack.count() == 3


def test_stack_empty_raises():
    with pytest.raises(IndexError):
        Stack().pop()
    with pytest.raises(IndexError):
        Stack().peek()


def test_stack_iterates_top_down(stack):
    assert list(stack) == ["banana", "pappa sandwich", "pao de queijo"]


def test_queue_enqueue():
    q = Queue()
    q.enqueue("pao de queijo")
    assert q.count() == 1


def test_queue_enqueue_lots(queue):
    assert queue.count() == 6


def test_queue_dequeue_is_fifo(queue):
    assert queue.dequeue() == "pao de queijo"
    assert queue.dequeue() == "pappa sandwich"
    assert queue.count() == 4


def test_queue_remove(queue):
    assert queue.remove("banana")
    assert queue.count() == 5
    assert not queue.remove("something you won't find")
    assert queue.count() == 5


def test_queue_remove_last_then_enqueue(queue):
    assert queue.remove("chocolate chips")
    queue.enqueue("figs")
    assert queue.to_str().split(",")[-2:] == ["strawberries", "figs"]


def test_queue_peek(queue):
    assert queue.peek() == "pao de queijo"


def test_queue_empty_raises():
    with pytest.raises(IndexError):
        Queue().peek()
    with pytest.raises(IndexError):
        Queue().dequeue()


def test_queue_dequeue_until_empty_then_reuse(queue):
    while queue:
        queue.dequeue()
    assert queue.count() == 0
    queue.enqueue("again")
    assert queue.peek() == "again"
    assert list(queue) == ["again"]
