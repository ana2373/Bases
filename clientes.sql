DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50),
    ciudad VARCHAR(50),
    edad INTEGER,
    compras INTEGER
);

INSERT INTO clientes (nombre, ciudad, edad, compras) VALUES
('Ana','Bogotá',25,5),
('Luis','Cali',32,8),
('Carlos','Medellín',28,3),
('Marta','Bogotá',40,10),
('Pedro','Cali',22,2),
('Sofía','Medellín',35,6),
('Laura','Bogotá',29,4);