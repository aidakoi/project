

import sqlite3

cnt = sqlite3.connect('shop.db')


query='''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    username TEXT,
    password TEXT,
    address TEXT,
    score INTEGER
)
'''
cnt.execute(query)
cnt.commit()


query='''
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY,
    pname TEXT,
    price INTEGER,
    numbers INTEGER
)
'''
cnt.execute(query)
cnt.commit()


query='''
CREATE TABLE IF NOT EXISTS cart(
    id INTEGER PRIMARY KEY,
    uid INTEGER,
    pid INTEGER,
    numbers INTEGER
)
'''
cnt.execute(query)
cnt.commit()

query='''
CREATE TABLE IF NOT EXISTS orders(
    id INTEGER PRIMARY KEY,
    uid INTEGER,
    pid INTEGER,
    numbers INTEGER,
    order_date TEXT
)
'''
cnt.execute(query)
cnt.commit()

query='''
         SELECT * FROM products

'''
result=cnt.execute(query)
data=result.fetchall()

if len(data) == 0:
    query = 'INSERT INTO products(pname, price, numbers) VALUES ("asus laptop", 1200, 60)'
    cnt.execute(query)
    cnt.commit()

    query = 'INSERT INTO products(pname, price, numbers) VALUES ("iphone", 1500, 150)'
    cnt.execute(query)
    cnt.commit()

    query = 'INSERT INTO products(pname, price, numbers) VALUES ("macbook", 2000, 100)'
    cnt.execute(query)
    cnt.commit()

    query = 'INSERT INTO products(pname, price, numbers) VALUES ("tv", 3000, 90)'
    cnt.execute(query)
    cnt.commit()

    query = 'INSERT INTO products(pname, price, numbers) VALUES ("surface", 2500, 100)'
    cnt.execute(query)
    cnt.commit()


query='''
      SELECT * FROM users WHERE username="admin"


'''
result=cnt.execute(query)
data=result.fetchall()

if len(data) == 0:
  query='INSERT INTO users(username, password, address, score) VALUES ("admin", "123456789", "rasht", 0)'
  cnt.execute(query)
  cnt.commit()
