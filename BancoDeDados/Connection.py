import sqlite3

conn = sqlite3.connect("Ecommerce.db")
cur = conn.cursor()

# tabela de pedidos
cur.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    order_id TEXT PRIMARY KEY,
    cliente_id INTEGER,
    qtd_itens INTEGER,
    valor_total REAL,
    created_at TEXT
)
""")

# tabela de itens do pedido
cur.execute("""
CREATE TABLE IF NOT EXISTS pedido_itens (
    item_id INTEGER,
    order_id TEXT,
    name TEXT,
    price REAL,
    FOREIGN KEY (order_id) REFERENCES pedidos(order_id)
)
""")

conn.commit()
conn.close()

print("Banco e tabelas criados com sucesso")
