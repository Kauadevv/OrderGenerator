import json
import time

with open("BancoDeDados/Payments.jsonl", "r", encoding="utf-8") as f:

    while True:
        linha = f.readline()
        if not linha:
            time.sleep(0.2)
            continue
        evento = json.loads(linha)

        print(evento)


