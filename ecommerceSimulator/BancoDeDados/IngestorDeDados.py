import sqlite3
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "Ecommerce.db"
FILE_PATH = BASE_DIR / "Orders.jsonl"
CURSOR_FILE = BASE_DIR / "cursor.txt"

def conectar_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_cursor():
    if CURSOR_FILE.exists():
        return int(CURSOR_FILE.read_text())
    return 0


def save_cursor(n):
    CURSOR_FILE.write_text(str(n))


def inserir_pedido(cur, evento):
    cur.execute("""
        INSERT OR IGNORE INTO pedidos (
            order_id, cliente_id, qtd_itens, valor_total, created_at
        ) VALUES (?, ?, ?, ?, ?)
    """, (
        evento["order_id"],
        evento["cliente_id"],
        evento["qtd_itens"],
        evento["valor_total"],
        evento["created_at"]
    ))


def inserir_itens(cur, evento):
    for item in evento["itens"]:
        cur.execute("""
            INSERT OR IGNORE INTO pedido_itens (
                order_id, item_id, name, price
            ) VALUES (?, ?, ?, ?)
        """, (
            evento["order_id"],
            item["id"],
            item["name"],
            item["price"]
        ))


def consumir():
    conn = conectar_db()
    cur = conn.cursor()

    last_line = get_cursor()
    current_line = last_line

    try:
        conn.execute("BEGIN")

        with open(FILE_PATH, "r", encoding="utf-8") as f:
            for i, linha in enumerate(f):
                if i < last_line:
                    continue

                evento = json.loads(linha)

                inserir_pedido(cur, evento)
                inserir_itens(cur, evento)

                current_line = i + 1

        conn.commit()
        save_cursor(current_line)

        print(f"Processo concluído: {current_line}")

    except Exception as e:
        conn.rollback()
        print("Erro na ingestão:", e)
        raise e

    finally:
        conn.close()


if __name__ == "__main__":
    consumir()
