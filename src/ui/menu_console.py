from src.dao.producto_dao import ProductoDAO
from src.dao.venta_dao import VentaDAO
from src.services.pos_service import POSService

class MenuConsole:
    def __init__(self):
        self.producto_dao = ProductoDAO()
        self.venta_dao = VentaDAO()
        self.pos_service = POSService()

    def run(self):
        while True:
            print("\n==== MINI POS ====")
            print("1) Listar productos")
            print("2) Crear producto")
            print("3) Actualizar producto")
            print("4) Eliminar producto (lógico)")
            print("5) Registrar venta")
            print("6) Listar ventas")
            print("7) Ver detalle de venta")
            print("0) Salir")
            op = input("Opción: ").strip()

            if op == "1":
                self.listar_productos()
            elif op == "2":
                self.crear_producto()
            elif op == "3":
                self.actualizar_producto()
            elif op == "4":
                self.eliminar_producto()
            elif op == "5":
                self.registrar_venta()
            elif op == "6":
                self.listar_ventas()
            elif op == "7":
                self.ver_detalle_venta()
            elif op == "0":
                print("Chao 👋")
                break
            else:
                print("Opción inválida")

    def listar_productos(self):
        productos = self.producto_dao.listar()
        print("\nID | NOMBRE | PRECIO | STOCK")
        for p in productos:
            print(f"{p['id']} | {p['nombre']} | {p['precio']} | {p['stock']}")

    def crear_producto(self):
        nombre = input("Nombre: ").strip()
        precio = float(input("Precio: ").strip())
        stock = int(input("Stock: ").strip())
        pid = self.producto_dao.crear(nombre, precio, stock)
        print(f"Producto creado con id={pid}")

    def actualizar_producto(self):
        pid = int(input("ID producto: ").strip())
        p = self.producto_dao.obtener_por_id(pid)
        if not p:
            print("No existe")
            return
        nombre = input(f"Nombre [{p['nombre']}]: ").strip() or p["nombre"]
        precio_txt = input(f"Precio [{p['precio']}]: ").strip()
        stock_txt = input(f"Stock [{p['stock']}]: ").strip()
        precio = float(precio_txt) if precio_txt else float(p["precio"])
        stock = int(stock_txt) if stock_txt else int(p["stock"])
        ok = self.producto_dao.actualizar(pid, nombre, precio, stock, p["activo"])
        print("Actualizado ✅" if ok else "No se actualizó")

    def eliminar_producto(self):
        pid = int(input("ID producto: ").strip())
        ok = self.producto_dao.eliminar_logico(pid)
        print("Eliminado lógico ✅" if ok else "No se eliminó")

    def registrar_venta(self):
        print("\n--- Registrar venta ---")
        print("Ingresa items. Ejemplo: producto_id=1 cantidad=2")
        items = []
        while True:
            pid_txt = input("Producto ID (enter para terminar): ").strip()
            if pid_txt == "":
                break
            cant_txt = input("Cantidad: ").strip()
            items.append({"producto_id": int(pid_txt), "cantidad": int(cant_txt)})

        res = self.pos_service.registrar_venta(items)
        print(res)

    def listar_ventas(self):
        ventas = self.venta_dao.listar_ventas()
        print("\nID | FECHA | SUBTOTAL | IVA | TOTAL")
        for v in ventas:
            print(f"{v['id']} | {v['fecha']} | {v['subtotal']} | {v['iva']} | {v['total']}")

    def ver_detalle_venta(self):
        vid = int(input("ID venta: ").strip())
        data = self.venta_dao.detalle_venta(vid)
        if not data["venta"]:
            print("No existe la venta")
            return
        v = data["venta"]
        print(f"\nVenta {v['id']} - {v['fecha']}")
        print(f"Subtotal: {v['subtotal']} | IVA: {v['iva']} | Total: {v['total']}")
        print("\nDETALLE:")
        for d in data["detalle"]:
            print(f"- {d['nombre']} (id={d['producto_id']}): {d['cantidad']} x {d['precio_unitario']} = {d['subtotal_linea']}")
