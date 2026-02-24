from __future__ import annotations
from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def discount_amount(self, subtotal: float) -> float: ...

class NormalDiscount(DiscountStrategy):
    def discount_amount(self, subtotal: float) -> float:
        return 0.0

class PremiumDiscount(DiscountStrategy):
    def discount_amount(self, subtotal: float) -> float:
        return subtotal * 0.10

class VIPDiscount(DiscountStrategy):
    def discount_amount(self, subtotal: float) -> float:
        return subtotal * 0.20

def get_discount_strategy(tipo_cliente: str) -> DiscountStrategy:
    t = (tipo_cliente or "").lower()
    if t == "premium":
        return PremiumDiscount()
    if t == "vip":
        return VIPDiscount()
    return NormalDiscount()