# MiniPOS (Python + MySQL) 🛒💳

Sistema de ventas tipo **caja registradora (POS)** con control de inventario.  
Permite administrar productos (CRUD) y registrar ventas con detalle, cálculo de IVA y descuento automático de stock.

Este proyecto fue desarrollado como parte de un trabajo de titulación / portafolio, aplicando **POO**, arquitectura por capas y una **base de datos relacional**.

---

## ✅ Funcionalidades

### Productos
- Crear producto (nombre, precio, stock)
- Listar productos activos
- Actualizar producto (nombre, precio, stock)
- Eliminar producto (eliminación lógica: `activo = 0`)

### Ventas
- Registrar una venta con múltiples ítems (producto + cantidad)
- Validación de stock (no permite vender más de lo disponible)
- Cálculo automático:
  - `subtotal`
  - `IVA (19%)`
  - `total`
- Descuento automático de stock al confirmar la venta
- Listado de ventas y visualización del detalle de una venta

---

## 🧱 Arquitectura del proyecto (por capas)

- **models/**: modelos POO (Producto, Venta, DetalleVenta)
- **dao/**: acceso a datos (consultas SQL)
- **services/**: lógica de negocio (validaciones, transacciones)
- **ui/**: interfaz en consola (menú)
- **db/**: conexión a MySQL

---

## 🗄️ Base de datos

**Motor:** MySQL  
**BD:** `minipos_db`

Tablas:
- `productos`
- `ventas`
- `venta_detalle`

Incluye **trigger** para evitar stock negativo como seguridad adicional.

---

## 📦 Requisitos

- Python 3.10+ (recomendado)
- MySQL Server
- MySQL Workbench
- Paquete Python:
  - `mysql-connector-python`

---

## ⚙️ Instalación y configuración

### 1) Crear la base de datos y tablas
En **MySQL Workbench**, ejecutar en este orden:

1. `sql/schema.sql` (crea BD, tablas, índices, trigger)
2. `sql/seed.sql` (inserta productos de prueba)

Verificación rápida:
```sql
USE minipos_db;
SHOW TABLES;
SELECT * FROM productos;