from __future__ import annotations
from abc import ABC, abstractmethod

class OrderState(ABC):
    name: str

    @abstractmethod
    def next(self) -> "OrderState": ...

    @abstractmethod
    def can_cancel(self) -> bool: ...

class PendienteState(OrderState):
    name = "PENDIENTE"
    def next(self) -> OrderState:
        return ProcesandoState()
    def can_cancel(self) -> bool:
        return True

class ProcesandoState(OrderState):
    name = "PROCESANDO"
    def next(self) -> OrderState:
        return EnviadoState()
    def can_cancel(self) -> bool:
        return False

class EnviadoState(OrderState):
    name = "ENVIADO"
    def next(self) -> OrderState:
        return EntregadoState()
    def can_cancel(self) -> bool:
        return False

class EntregadoState(OrderState):
    name = "ENTREGADO"
    def next(self) -> OrderState:
        return self
    def can_cancel(self) -> bool:
        return False

def state_from_name(name: str) -> OrderState:
    n = (name or "").upper()
    if n == "PROCESANDO":
        return ProcesandoState()
    if n == "ENVIADO":
        return EnviadoState()
    if n == "ENTREGADO":
        return EntregadoState()
    return PendienteState()