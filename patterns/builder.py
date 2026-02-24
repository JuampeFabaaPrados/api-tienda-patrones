from __future__ import annotations
from typing import List, Dict, Any
from models.order import Order, OrderItem
from core.db import InMemoryDB
from patterns.discount_strategy import get_discount_strategy
from patterns.payment_factory import PaymentFactory

class OrderBuilder:
    def __init__(self, db: InMemoryDB, order_id: str, cliente: str, tipo_cliente: str, metodo_pago: str):
        self.db = db
        self.order = Order(
            id=order_id,
            cliente=cliente,
            tipo_cliente=tipo_cliente,
            metodo_pago=metodo_pago
        )

    def add_items(self, items_req: List[Dict[str, Any]]) -> "OrderBuilder":
        items: List[OrderItem] = []
        subtotal = 0.0

        for it in items_req:
            pid = it.get("producto_id")
            cantidad = int(it.get("cantidad", 0))
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser > 0")

            prod = self.db.products.get(pid)
            if prod is None:
                raise ValueError(f"Producto no existe: {pid}")

            total_linea = prod.precio * cantidad
            subtotal += total_linea
            items.append(OrderItem(
                producto_id=pid,
                cantidad=cantidad,
                nombre=prod.nombre,
                precio_unitario=prod.precio,
                total_linea=total_linea
            ))

        self.order.items = items
        self.order.subtotal = subtotal
        return self

    def apply_discount(self) -> "OrderBuilder":
        strategy = get_discount_strategy(self.order.tipo_cliente)
        self.order.descuento = strategy.discount_amount(self.order.subtotal)
        self.order.total = self.order.subtotal - self.order.descuento
        return self

    def process_payment(self) -> "OrderBuilder":
        pm = PaymentFactory.create(self.order.metodo_pago)
        pm.pay(self.order.total)
        self.order.metodo_pago = pm.display_name()
        return self

    def build(self) -> Order:
        return self.order