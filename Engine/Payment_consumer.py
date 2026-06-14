import json
import time

from Payments import Payments


def loadOffset():

    try:
        with open("offset.txt", "r") as f:
            return int(f.read())

    except FileNotFoundError:
        return 0

def salvarOffset(offset):

    with open("offset.txt", "w") as f:
        f.write(str(offset))


def saveFails(evento):

    with open(
        r"C:\Users\User\EcommerceSimulator\ecommerceSimulator\BancoDeDados\Payments_Falhas.jsonl",
        "a",
        encoding="utf-8"
    ) as arquivo:

        arquivo.write(
            json.dumps(evento, ensure_ascii=False)
            + "\n"
        )

def loadProcessedOrders():

    try:

        with open("processed_orders.json", "r") as f:
            return set(json.load(f))

    except FileNotFoundError:
        return set()


def saveProcessedOrders(processed_orders):

    with open("processed_orders.json", "w") as f:
        json.dump(list(processed_orders), f)

processed_orders = loadProcessedOrders()

offset = loadOffset()

with open(
    r"C:\Users\User\EcommerceSimulator\ecommerceSimulator\BancoDeDados\Orders.jsonl",
    "r",
    encoding="utf-8"
) as orders:

    while True:

        orders.seek(offset)

        linha = orders.readline()

        if not linha:
            time.sleep(0.5)
            continue

        offset = orders.tell()

        salvarOffset(offset)

        try:
            evento = json.loads(linha)

        except json.JSONDecodeError as erro:

            print("JSON inválido:", erro)

            continue

        print(evento)

        if evento.get("event_type") != "ORDER_CREATED":

            saveFails(evento)

            continue

        order_id = evento["order_id"]

        # EVITA REPROCESSAMENTO
        if order_id in processed_orders:

            print(f"Pedido {order_id} já processado.")

            continue

        payment = Payments(
            order_id=order_id,
            amount=evento["valor_total"]
        )

        resultado = payment.process_payment()

        print(resultado)

        # SALVA COMO PROCESSADO
        processed_orders.add(order_id)

        saveProcessedOrders(processed_orders)