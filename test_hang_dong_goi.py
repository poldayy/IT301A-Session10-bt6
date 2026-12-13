import pytest
from hang_dong_goi import PackingQueue


def test_one():
    q = PackingQueue()
    q.enqueue('A')
    assert q.size() == 1
    assert q.peek() == q.dequeue() == 'A'
    assert q.size() == 0 and q.head is None and q.tail is None


def test_refill():
    q = PackingQueue()
    q.enqueue('A')
    assert q.dequeue() == 'A'
    assert q.tail is None
    q.enqueue('B')
    q.enqueue('C')
    assert q.dequeue() == 'B'
    assert q.dequeue() == 'C'
    assert q.size() == 0 and q.head is None and q.tail is None


def test_empty():
    q = PackingQueue()
    for method in (q.peek, q.dequeue):
        with pytest.raises(IndexError, match='^hàng đợi rỗng$'):
            method()
    assert q.size() == 0


def test_interleaved():
    q = PackingQueue()
    q.enqueue('A')
    q.enqueue('B')
    q.enqueue('C')
    assert q.peek() == 'A' and q.size() == 3
    assert q.dequeue() == 'A'
    q.enqueue('D')
    assert q.peek() == 'B'
    assert q.dequeue() == 'B'
    assert q.dequeue() == 'C'
    assert q.dequeue() == 'D'
    assert q.size() == 0 and q.head is None and q.tail is None
