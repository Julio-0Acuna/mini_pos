from src.db.connection import get_conn

class VentaDAO:
    def crear_venta(self, conn, subtotal: float, iva: float, total: float) -> int:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO ventas (subtotal, iva, total) VALUES (%s, %s, %s)",
            (subtotal, iva, total),
        )
        return cur.lastrowid

    def agregar_detalle(self, conn, venta_id: int, producto_id: int, cantidad: int, precio_unitario: float, subtotal_linea: float) -> int:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO venta_detalle (venta_id, producto_id, cantidad, precio_unitario, subtotal_linea)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (venta_id, producto_id, cantidad, precio_unitario, subtotal_linea),
        )
        return cur.lastrowid

    def listar_ventas(self) -> list[dict]:
        conn = get_conn()
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute("SELECT id, fecha, subtotal, iva, total FROM ventas ORDER BY id DESC")
            return cur.fetchall()
        finally:
            conn.close()

    def detalle_venta(self, venta_id: int) -> dict:
        conn = get_conn()
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute("SELECT id, fecha, subtotal, iva, total FROM ventas WHERE id=%s", (venta_id,))
            cab = cur.fetchone()
            cur.execute(
                """
                SELECT vd.id, vd.producto_id, p.nombre, vd.cantidad, vd.precio_unitario, vd.subtotal_linea
                FROM venta_detalle vd
                JOIN productos p ON p.id = vd.producto_id
                WHERE vd.venta_id=%s
                ORDER BY vd.id
                """,
                (venta_id,),
            )
            det = cur.fetchall()
            return {"venta": cab, "detalle": det}
        finally:
            conn.close()