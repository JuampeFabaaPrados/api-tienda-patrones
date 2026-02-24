from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Dict, Any
from datetime import datetime, timezone

@dataclass
class OrderItem:
    producto_id: str
    cantidad: int
    nombre: str
    precio_unitario: float
    total_linea: float

    def to_dict(self) -> dict:
        return {
            "producto_id": self.producto_id,
            "cantidad": self.cantidad,
            "nombre": self.nombre,
            "precio_unitario": self.precio_unitario,
            "total_linea": self.total_linea,
        }

@dataclass
class Order:
    id: str
    cliente: str
    tipo_cliente: str
    metodo_pago: str
    estado: str = "PENDIENTE"
    items: List[OrderItem] = field(default_factory=list)
    subtotal: float = 0.0
    descuento: float = 0.0
    total: float = 0.0
    creado_en: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    _state_obj: Any = None
    _notifier: Any = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "cliente": self.cliente,
            "tipo_cliente": self.tipo_cliente,
            "estado": self.estado,
            "items": [it.to_dict() for it in self.items],
            "subtotal": round(self.subtotal, 2),
            "descuento": round(self.descuento, 2),
            "total": round(self.total, 2),
            "metodo_pago": self.metodo_pago,
            "creado_en": self.creado_en,
        }