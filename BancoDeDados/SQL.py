import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "Ecommerce.db"

def conectar_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

sql = "SELECT COUNT(*) FROM pedido_itens;"

conn = conectar_db()
cursor = conn.cursor()

resultado = cursor.execute(sql).fetchone()

print(f"Total de pedidos: {resultado[0]}")

conn.close()
