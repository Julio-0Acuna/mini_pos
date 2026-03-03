CREATE DATABASE IF NOT EXISTS minipos_db
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_unicode_ci;

USE minipos_db;

-- Productos
CREATE TABLE IF NOT EXISTS productos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  precio DECIMAL(10,2) NOT NULL,
  stock INT NOT NULL,
  activo TINYINT(1) NOT NULL DEFAULT 1,
  creado_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  actualizado_en TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  CONSTRAINT chk_precio_no_negativo CHECK (precio >= 0),
  CONSTRAINT chk_stock_no_negativo CHECK (stock >= 0)
);

CREATE INDEX idx_productos_nombre ON productos(nombre);

-- Ventas (cabecera)
CREATE TABLE IF NOT EXISTS ventas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  fecha TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  subtotal DECIMAL(12,2) NOT NULL,
  iva DECIMAL(12,2) NOT NULL,
  total DECIMAL(12,2) NOT NULL,
  CONSTRAINT chk_subtotal_no_negativo CHECK (subtotal >= 0),
  CONSTRAINT chk_iva_no_negativo CHECK (iva >= 0),
  CONSTRAINT chk_total_no_negativo CHECK (total >= 0)
);

CREATE INDEX idx_ventas_fecha ON ventas(fecha);

-- Detalle de venta
CREATE TABLE IF NOT EXISTS venta_detalle (
  id INT AUTO_INCREMENT PRIMARY KEY,
  venta_id INT NOT NULL,
  producto_id INT NOT NULL,
  cantidad INT NOT NULL,
  precio_unitario DECIMAL(10,2) NOT NULL,
  subtotal_linea DECIMAL(12,2) NOT NULL,
  CONSTRAINT fk_detalle_venta
    FOREIGN KEY (venta_id) REFERENCES ventas(id)
    ON DELETE CASCADE,
  CONSTRAINT fk_detalle_producto
    FOREIGN KEY (producto_id) REFERENCES productos(id),
  CONSTRAINT chk_cantidad_positiva CHECK (cantidad > 0),
  CONSTRAINT chk_precio_unit_no_negativo CHECK (precio_unitario >= 0),
  CONSTRAINT chk_subtotal_linea_no_negativo CHECK (subtotal_linea >= 0)
);

CREATE INDEX idx_detalle_venta_id ON venta_detalle(venta_id);
CREATE INDEX idx_detalle_producto_id ON venta_detalle(producto_id);

-- Trigger de seguridad: no permitir stock negativo (doble seguridad además del Python)
DELIMITER $$

CREATE TRIGGER trg_no_stock_negativo
BEFORE UPDATE ON productos
FOR EACH ROW
BEGIN
  IF NEW.stock < 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Stock insuficiente: no puede quedar negativo';
  END IF;
END$$

DELIMITER ;