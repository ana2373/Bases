DROP TABLE IF EXISTS productos;

CREATE TABLE productos (
    id SERIAL PRIMARY KEY,
    producto VARCHAR(50),
    categoria VARCHAR(50),
    precio NUMERIC,
    stock INTEGER
);

INSERT INTO productos (producto, categoria, precio, stock) VALUES
('Laptop','Tecnología',900,10),
('Mouse','Tecnología',20,150),
('Teclado','Tecnología',35,120),
('Monitor','Tecnología',250,30),
('Tablet','Tecnología',300,25),
('Impresora','Tecnología',180,15);