from __future__ import annotations
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def display_name(self) -> str: ...

    @abstractmethod
    def pay(self, amount: float) -> None: ...

class CreditCardPayment(PaymentMethod):
    def display_name(self) -> str:
        return "Tarjeta de crédito"

    def pay(self, amount: float) -> None:
        return

class PayPalPayment(PaymentMethod):
    def display_name(self) -> str:
        return "PayPal"

    def pay(self, amount: float) -> None:
        return

class BankTransferPayment(PaymentMethod):
    def display_name(self) -> str:
        return "Transferencia bancaria"

    def pay(self, amount: float) -> None:
        return

class PaymentFactory:
    @staticmethod
    def create(metodo_pago: str) -> PaymentMethod:
        m = (metodo_pago or "").lower()
        if m in ("tarjeta", "credit_card", "card"):
            return CreditCardPayment()
        if m in ("paypal",):
            return PayPalPayment()
        if m in ("transferencia", "bank_transfer", "transfer"):
            return BankTransferPayment()
        raise ValueError(f"Método de pago no soportado: {metodo_pago}")