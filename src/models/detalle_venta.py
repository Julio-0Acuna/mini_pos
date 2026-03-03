from dataclasses import dataclass

@dataclass
class DetalleVenta:
    id: int | None
    venta_id: int
    producto_id: int
    cantidad: int
    precio_unitario: float
    subtotal_linea: float
