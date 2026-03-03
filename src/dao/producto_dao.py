from src.db.connection import get_conn

class ProductoDAO:
    def crear(self, nombre: str, precio: float, stock: int) -> int:
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO productos (nombre, precio, stock) VALUES (%s, %s, %s)",
                (nombre, precio, stock),
            )
            conn.commit()
            return cur.lastrowid
        finally:
            conn.close()

    def listar(self) -> list[dict]:
        conn = get_conn()
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute("SELECT id, nombre, precio, stock, activo FROM productos WHERE activo=1 ORDER BY id")
            return cur.fetchall()
        finally:
            conn.close()

    def obtener_por_id(self, producto_id: int) -> dict | None:
        conn = get_conn()
        try:
            cur = conn.cursor(dictionary=True)
            cur.execute(
                "SELECT id, nombre, precio, stock, activo FROM productos WHERE id=%s",
                (producto_id,),
            )
            row = cur.fetchone()
            return row
        finally:
            conn.close()

    def actualizar(self, producto_id: int, nombre: str, precio: float, stock: int, activo: int = 1) -> bool:
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                """
                UPDATE productos
                SET nombre=%s, precio=%s, stock=%s, activo=%s
                WHERE id=%s
                """,
                (nombre, precio, stock, activo, producto_id),
            )
            conn.commit()
            return cur.rowcount == 1
        finally:
            conn.close()

    def eliminar_logico(self, producto_id: int) -> bool:
        conn = get_conn()
        try:
            cur = conn.cursor()
            cur.execute("UPDATE productos SET activo=0 WHERE id=%s", (producto_id,))
            conn.commit()
            return cur.rowcount == 1
        finally:
            conn.close()