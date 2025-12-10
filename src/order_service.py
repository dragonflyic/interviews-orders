# src/order_service.py
from dataclasses import dataclass
from typing import Optional, TypedDict


class OrderDict(TypedDict):
    id: int
    amount: Optional[int]
    priority: Optional[bool]


@dataclass
class ProcessedOrder:
    id: int
    status: str
    priority: bool


def validate_order(order: OrderDict) -> bool:
    if "amount" not in order or order["amount"] is None or order["amount"] <= 0:
        return False
    return True


def process_single_order(order: OrderDict) -> ProcessedOrder:
    if not validate_order(order):
        return ProcessedOrder(id=order.get("id"), status="error", priority=False)
    return ProcessedOrder(
        id=order.get("id"), status="ok", priority=bool(order.get("priority"))
    )


def process_orders(orders: list[OrderDict] | None) -> list[ProcessedOrder]:
    """Process a list of orders and return their validation status.

    Args:
        orders: A list of order dictionaries containing 'id', 'amount', and 'priority' fields.
                Can be None or empty.

    Returns:
        A list of ProcessedOrder objects sorted with priority orders first.
        Each order has status 'ok' if valid (amount > 0) or 'error' if invalid.
        Returns an empty list if input is None or empty.
    """
    if not orders or orders == []:
        return []

    results = [process_single_order(order) for order in orders]

    return sorted(results, key=lambda x: x.priority, reverse=True)
