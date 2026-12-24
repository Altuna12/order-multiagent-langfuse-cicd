CREATE TABLE customer (
    customer_id VARCHAR(20) PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    grade VARCHAR(20) NOT NULL,
    region VARCHAR(50),
    address VARCHAR(255)
);
INSERT INTO customer
    (customer_id, customer_name, grade, region, address)
VALUES
    ('C001', 'ABC Trading', 'Gold',
     'Ulaanbaatar', 'Sukhbaatar District, Ulaanbaatar'),

    ('C002', 'Global Logistics', 'Silver',
     'Darkhan', 'Darkhan District, Darkhan'),

    ('C003', 'Mongolia Industrial Supply', 'Bronze',
     'Erdenet', 'Bayan-Undur District, Erdenet');