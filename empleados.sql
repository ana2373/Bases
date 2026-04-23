DROP TABLE IF EXISTS empleados;

CREATE TABLE empleados (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50),
    departamento VARCHAR(50),
    salario NUMERIC,
    antiguedad INTEGER
);

INSERT INTO empleados (nombre, departamento, salario, antiguedad) VALUES
('Ana','TI',3500,5),
('Luis','Ventas',2800,3),
('Carlos','TI',4200,7),
('Marta','Recursos Humanos',3000,4),
('Pedro','Ventas',2600,2),
('Sofía','TI',3900,6),
('Laura','Ventas',3100,5);