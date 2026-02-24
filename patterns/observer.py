from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List

class Observer(ABC):
    @abstractmethod
    def update(self, order_id: str, new_state: str) -> None: ...

class CustomerNotifier(Observer):
    def update(self, order_id: str, new_state: str) -> None:
        return

class WarehouseNotifier(Observer):
    def update(self, order_id: str, new_state: str) -> None:
        return

class BillingNotifier(Observer):
    def update(self, order_id: str, new_state: str) -> None:
        return

class OrderNotifier:
    def __init__(self) -> None:
        self._subs: List[Observer] = []

    def subscribe(self, obs: Observer) -> None:
        self._subs.append(obs)

    def notify(self, order_id: str, new_state: str) -> None:
        for s in self._subs:
            s.update(order_id, new_state)

def default_notifier() -> OrderNotifier:
    n = OrderNotifier()
    n.subscribe(CustomerNotifier())
    n.subscribe(WarehouseNotifier())
    n.subscribe(BillingNotifier())
    return n