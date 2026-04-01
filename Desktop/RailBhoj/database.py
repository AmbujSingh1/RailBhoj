import sqlite3
import hashlib
import pandas as pd

DB_NAME = "railway_system.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY, password TEXT, role TEXT)')
    # Added 'total' column
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                  pnr TEXT, seat TEXT, items TEXT, 
                  total REAL, status TEXT)''') 
    conn.commit()
    conn.close()
def add_order(pnr, seat, items, total):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO orders(pnr, seat, items, total, status) VALUES (?,?,?,?,'Received')", 
              (pnr, seat, items, total))
    conn.commit()
    conn.close()
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def create_user(username, password, role):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users(username, password, role) VALUES (?,?,?)", (username, make_hashes(password), role))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def login_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT role FROM users WHERE username = ? AND password = ?", (username, make_hashes(password)))
    data = c.fetchone()
    conn.close()
    return data[0] if data else None

def get_all_orders():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM orders", conn)
    conn.close()
    return df# database.py (Add this function)

