import json
import random
import time
from datetime import datetime, timezone
from Engine.SeletorProduto import SeletorProduto
from Engine.OrderFactory import OrderFactory
from Engine.Payments import Payments
from uuid import uuid4

seletor = SeletorProduto()

with open("BancoDeDados/Orders.jsonl", "a", encoding="utf-8") as f:
    while True:

        # parâmetros da simulação:
        # faixa de ids por cliente
        # itens por pedido
        cliente = random.randint(1, 150)
        qtd_itens = random.randint(1, 5)

        # Seleciona produtos aleatórios para compor o pedido
        produtos = [seletor.produto_aleatorio() for _ in range(qtd_itens)]

        # Define se o pedido é mono ou multi
        pedido = OrderFactory.criar(cliente_id=cliente, produtos=produtos)

        # Evento no formato JSONL
        evento = {
            "event_type": "ORDER_CREATED",
            "order_id": str(uuid4()),
            "cliente_id": pedido.cliente_id,
            "qtd_itens": len(pedido.itens),
            "valor_total": round(sum(p["price"] for p in pedido.itens), 2),
            "itens": pedido.itens,
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        # Append only
        f.write(json.dumps(evento, ensure_ascii=False) + "\n")
        f.flush()

        #print(evento)

        time.sleep(0.5)
