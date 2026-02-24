from __future__ import annotations
from dataclasses import dataclass, field
from typing import Dict, Any
import itertools

@dataclass
class InMemoryDB:
    products: Dict[str, Any] = field(default_factory=dict)
    orders: Dict[str, Any] = field(default_factory=dict)
    _order_counter: Any = field(default_factory=lambda: itertools.count(1))

    def next_order_id(self) -> str:
        n = next(self._order_counter)
        return f"ord-{n:03d}"


class DBSingleton:
    _instance: InMemoryDB | None = None

    @classmethod
    def instance(cls) -> InMemoryDB:
        if cls._instance is None:
            cls._instance = InMemoryDB()
        return cls._instance