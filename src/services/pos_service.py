from src.db.connection import get_conn
from src.config import IVA_RATE

class POSService:
    """
    Servicio principal: registra ventas con transacción:
    - valida stock
    - inserta venta
    - inserta detalle
    - descuenta stock
    """
    def registrar_venta(self, items: list[dict]) -> dict:
        # items: [{"producto_id": 1, "cantidad": 2}, ...]
        if not items:
            return {"ok": False, "mensaje": "No hay ítems en la venta", "venta_id": None}

        conn = get_conn()
        try:
            conn.start_transaction()

            cur = conn.cursor(dictionary=True)

            # 1) Obtener productos y validar
            productos_map = {}
            for it in items:
                if it["cantidad"] <= 0:
                    raise ValueError("Cantidad debe ser mayor que 0")

                cur.execute("SELECT id, nombre, precio, stock, activo FROM productos WHERE id=%s", (it["producto_id"],))
                p = cur.fetchone()
                if not p:
                    raise ValueError(f"Producto no existe: id={it['producto_id']}")
                if p["activo"] != 1:
                    raise ValueError(f"Producto inactivo: {p['nombre']} (id={p['id']})")
                productos_map[p["id"]] = p

            for it in items:
                p = productos_map[it["producto_id"]]
                if p["stock"] < it["cantidad"]:
                    raise ValueError(f"Stock insuficiente para {p['nombre']}. Stock={p['stock']}, pedido={it['cantidad']}")

            # 2) Calcular totales
            subtotal = 0.0
            lineas = []
            for it in items:
                p = productos_map[it["producto_id"]]
                subtotal_linea = float(p["precio"]) * int(it["cantidad"])
                subtotal += subtotal_linea
                lineas.append({
                    "producto_id": p["id"],
                    "cantidad": int(it["cantidad"]),
                    "precio_unitario": float(p["precio"]),
                    "subtotal_linea": float(subtotal_linea),
                })

            iva = round(subtotal * IVA_RATE, 2)
            total = round(subtotal + iva, 2)
            subtotal = round(subtotal, 2)

            # 3) Insertar venta
            cur2 = conn.cursor()
            cur2.execute(
                "INSERT INTO ventas (subtotal, iva, total) VALUES (%s, %s, %s)",
                (subtotal, iva, total),
            )
            venta_id = cur2.lastrowid

            # 4) Insertar detalles y descontar stock
            for ln in lineas:
                cur2.execute(
                    """
                    INSERT INTO venta_detalle (venta_id, producto_id, cantidad, precio_unitario, subtotal_linea)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (venta_id, ln["producto_id"], ln["cantidad"], ln["precio_unitario"], ln["subtotal_linea"]),
                )

                # descuento stock (el trigger evita negativo)
                cur2.execute(
                    "UPDATE productos SET stock = stock - %s WHERE id=%s",
                    (ln["cantidad"], ln["producto_id"]),
                )

            conn.commit()
            return {"ok": True, "mensaje": "Venta registrada", "venta_id": venta_id, "subtotal": subtotal, "iva": iva, "total": total}

        except Exception as e:
            conn.rollback()
            return {"ok": False, "mensaje": str(e), "venta_id": None}
        finally:
            conn.close()