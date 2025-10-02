from tkinter.constants import INSERT

import pytest
import sqlite3



@pytest.fixture
def test_database():
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            age INTEGER
        )
    ''')

    cursor.execute('''
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            product TEXT,
            price REAL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    test_users = [
        (1, 'Alice', 'alice@test.com', 25),
        (2, 'Bob', 'bob@test.com', 30),
        (3, 'Charlie', 'charlie@test.com', 35),
        (4, 'David', 'david@test.com', 28),
        (5, 'Eva', 'eva@test.com', 32),
        (6, 'Frank', 'frank@test.com', 29),
        (7, 'Grace', 'grace@test.com', 27),
        (8, 'Henry', 'henry@test.com', 31),
        (9, 'Ivy', 'ivy@test.com', 26),
        (10, 'Jack', 'jack@test.com', 33),
        (11, 'Kate', 'kate@test.com', 24),
        (12, 'Leo', 'leo@test.com', 36),
        (13, 'Mia', 'mia@test.com', 29),
        (14, 'Noah', 'noah@test.com', 34),
        (15, 'Olivia', 'olivia@test.com', 28),
        (16, 'Paul', 'paul@test.com', 30),
        (17, 'Quinn', 'quinn@test.com', 25),
        (18, 'Ryan', 'ryan@test.com', 32),
        (19, 'Sophia', 'sophia@test.com', 27),
        (20, 'Tom', 'tom@test.com', 35),
        (21, 'Uma', 'uma@test.com', 26),
        (22, 'Victor', 'victor@test.com', 31),
        (23, 'Wendy', 'wendy@test.com', 29),
        (24, 'Xavier', 'xavier@test.com', 33),
        (25, 'Yara', 'yara@test.com', 24),
        (26, 'Zane', 'zane@test.com', 37),
        (27, 'Anna', 'anna@test.com', 28),
        (28, 'Ben', 'ben@test.com', 30),
        (29, 'Cara', 'cara@test.com', 25),
        (30, 'Dan', 'dan@test.com', 32),
        (31, 'Emma', 'emma@test.com', 27),
        (32, 'Finn', 'finn@test.com', 34),
        (33, 'Gina', 'gina@test.com', 26),
        (34, 'Hank', 'hank@test.com', 31),
        (35, 'Iris', 'iris@test.com', 29),
        (36, 'Jake', 'jake@test.com', 33),
        (37, 'Luna', 'luna@test.com', 24),
        (38, 'Mike', 'mike@test.com', 36),
        (39, 'Nina', 'nina@test.com', 28),
        (40, 'Oscar', 'oscar@test.com', 30),
        (41, 'Paige', 'paige@test.com', 25),
        (42, 'Quincy', 'quincy@test.com', 32),
        (43, 'Rose', 'rose@test.com', 27),
        (44, 'Sam', 'sam@test.com', 35),
        (45, 'Tara', 'tara@test.com', 26),
        (46, 'Umar', 'umar@test.com', 31),
        (47, 'Vera', 'vera@test.com', 29),
        (48, 'Will', 'will@test.com', 33),
        (49, 'Xena', 'xena@test.com', 24),
        (50, 'Zoe', 'zoe@test.com', 37)
    ]

    test_orders = [
        (1, 1, 'Laptop', 999.99),
        (2, 1, 'Mouse', 29.99),
        (3, 2, 'Keyboard', 79.99),
        (4, 3, 'Monitor', 299.99),
        (5, 4, 'Headphones', 149.99),
        (6, 5, 'Tablet', 399.99),
        (7, 6, 'Smartphone', 899.99),
        (8, 7, 'Printer', 199.99),
        (9, 8, 'Scanner', 159.99),
        (10, 9, 'Webcam', 79.99),
        (11, 10, 'Microphone', 129.99),
        (12, 10, 'Speakers', 89.99),
        (13, 12, 'Router', 69.99),
        (14, 13, 'External HDD', 119.99),
        (15, 14, 'USB Flash', 39.99),
        (16, 15, 'Graphics Card', 499.99),
        (17, 15, 'RAM', 89.99),
        (18, 17, 'Motherboard', 199.99),
        (19, 18, 'Processor', 299.99),
        (20, 18, 'Power Supply', 129.99),
        (21, 20, 'Laptop', 1299.99),
        (22, 21, 'Mouse', 19.99),
        (23, 21, 'Keyboard', 99.99),
        (24, 23, 'Monitor', 399.99),
        (25, 24, 'Headphones', 79.99),
        (26, 25, 'Tablet', 299.99),
        (27, 25, 'Smartphone', 799.99),
        (28, 27, 'Printer', 249.99),
        (29, 28, 'Scanner', 199.99),
        (30, 28, 'Webcam', 49.99),
        (31, 30, 'Microphone', 89.99),
        (32, 31, 'Speakers', 129.99),
        (33, 32, 'Router', 89.99),
        (34, 32, 'External HDD', 89.99),
        (35, 34, 'USB Flash', 24.99),
        (36, 35, 'Graphics Card', 399.99),
        (37, 35, 'RAM', 119.99),
        (38, 37, 'Motherboard', 179.99),
        (39, 38, 'Processor', 399.99),
        (40, 38, 'Power Supply', 99.99),
        (41, 40, 'Laptop', 899.99),
        (42, 40, 'Mouse', 39.99),
        (43, 42, 'Keyboard', 129.99),
        (44, 43, 'Monitor', 349.99),
        (45, 43, 'Headphones', 199.99),
        (46, 45, 'Tablet', 499.99),
        (47, 45, 'Smartphone', 999.99),
        (48, 47, 'Printer', 179.99),
        (49, 48, 'Scanner', 139.99),
        (50, 48, 'Webcam', 99.99)
    ]

    cursor.executemany('INSERT INTO users VALUES (?, ?, ?, ?)', test_users)
    cursor.executemany('INSERT INTO orders VALUES (?, ?, ?, ?)', test_orders)

    yield conn
    conn.close()