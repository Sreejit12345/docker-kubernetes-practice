CREATE DATABASE IF NOT EXISTS shop_db;

USE shop_db;

CREATE TABLE products (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
price DECIMAL(10, 2) NOT NULL,
in_stock BOOLEAN DEFAULT TRUE,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


INSERT INTO products (name, price, in_stock)
VALUES ('Mechanical Keyboard', 3499.00, TRUE);

INSERT INTO products (name, price, in_stock)
VALUES
    ('Wireless Mouse', 1299.50, TRUE),
    ('USB-C Hub', 1899.00, FALSE);