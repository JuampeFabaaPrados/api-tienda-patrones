from dataclasses import dataclass

@dataclass(frozen=True)
class Product:
    id: str
    nombre: str
    precio: float
    categoria: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria,
        }