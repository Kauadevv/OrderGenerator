import json
from collections import Counter

count = 0

with open(
    r"C:\Users\User\EcommerceSimulator\ecommerceSimulator\BancoDeDados\Orders.jsonl",
    "r",
    encoding="utf-8"
) as f:
    for linha in f:

        evento = json.loads(linha)

        if evento.get("event_type") == "ORDER_CREATED":
            count += 1

    print(count)