from __future__ import annotations
import json
from abc import ABC, abstractmethod
from models.order import Order

class Exporter(ABC):
    @abstractmethod
    def export(self) -> str: ...

class BaseOrderExporter(Exporter):
    def __init__(self, order: Order):
        self.order = order

    def export(self) -> str:
        return json.dumps(self.order.to_dict(), ensure_ascii=False)

class JsonOrderExporter(BaseOrderExporter):
    def export(self) -> str:
        return json.dumps(self.order.to_dict(), ensure_ascii=False, indent=2)

class TextOrderExporter(BaseOrderExporter):
    def export(self) -> str:
        o = self.order
        lines = [
            f"Pedido {o.id}",
            f"Cliente: {o.cliente} ({o.tipo_cliente})",
            f"Estado: {o.estado}",
            "Items:"
        ]
        for it in o.items:
            lines.append(f" - {it.nombre} x{it.cantidad} = {it.total_linea:.2f}")
        lines += [
            f"Subtotal: {o.subtotal:.2f}",
            f"Descuento: {o.descuento:.2f}",
            f"Total: {o.total:.2f}",
            f"Pago: {o.metodo_pago}",
            f"Creado: {o.creado_en}",
        ]
        return "\n".join(lines)

def get_exporter(order: Order, formato: str) -> Exporter:
    f = (formato or "json").lower()
    if f in ("texto", "txt", "text"):
        return TextOrderExporter(order)
    return JsonOrderExporter(order)