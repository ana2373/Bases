DROP TABLE IF EXISTS ventas;

CREATE TABLE ventas (
    id SERIAL PRIMARY KEY,
    fecha DATE,
    producto VARCHAR(50),
    ciudad VARCHAR(50),
    cantidad INTEGER,
    precio_unitario NUMERIC
);

INSERT INTO ventas (fecha, producto, ciudad, cantidad, precio_unitario) VALUES
('2025-01-10','Laptop','Bogotá',2,900),
('2025-01-12','Mouse','Cali',5,20),
('2025-01-15','Teclado','Medellín',3,35),
('2025-01-18','Monitor','Bogotá',1,250),
('2025-01-20','Mouse','Cali',4,20),
('2025-01-22','Laptop','Medellín',1,900),
('2025-01-25','Teclado','Bogotá',2,35),
('2025-01-27','Monitor','Cali',2,250);