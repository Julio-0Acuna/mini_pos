from dataclasses import dataclass
from datetime import datetime

@dataclass
class Venta:
    id: int | None
    fecha: datetime | None
    subtotal: float
    iva: float
    total: float
