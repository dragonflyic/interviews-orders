# tests/test_order_service.py
from src.order_service import OrderDict, process_orders


def test_ok_basic():
    data = [OrderDict(id=1, amount=100, priority=False)]
    out = process_orders(data)
    assert out[0].status == "ok"


def test_error_amount_zero():
    data = [OrderDict(id=2, amount=0, priority=False)]
    out = process_orders(data)
    assert out[0].status == "error"


def test_sort_order():
    data = [
        OrderDict(id=1, amount=100, priority=False),
        OrderDict(id=2, amount=50, priority=True),
    ]
    out = process_orders(data)
    assert out[0].status == "ok"
    assert out[1].status == "ok"
    assert out[0].id == 2
    assert out[1].id == 1


def test_missing_priority_should_default_to_false():
    data = [
        OrderDict(id=1, amount=100, priority=None),
        OrderDict(id=2, amount=50, priority=None),
    ]
    out = process_orders(data)
    assert out[0].priority is False
    assert out[1].priority is False


def test_missing_amount():
    data = [
        OrderDict(id=1, amount=None, priority=False),
        OrderDict(id=2, amount=-50, priority=False),
    ]
    out = process_orders(data)
    assert out[0].status == "error"
    assert out[1].status == "error"


def test_all_priority_orders():
    data = [
        OrderDict(id=1, amount=100, priority=True),
        OrderDict(id=2, amount=50, priority=True),
        OrderDict(id=3, amount=25, priority=False),
    ]
    out = process_orders(data)
    assert out[0].status == "ok"
    assert out[1].status == "ok"
    assert out[2].status == "ok"
    assert out[0].id == 1
    assert out[1].id == 2
    assert out[2].id == 3


def test_empty_input():
    data = []
    out = process_orders(data)
    assert out == []


def test_none_input():
    data = None
    out = process_orders(data)
    assert out == []
