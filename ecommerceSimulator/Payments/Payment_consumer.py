import json
import time

from ecommerceSimulator.Payments.Payments import Payments
ORDERS_FILE = r"C:\Users\User\EcommerceSimulator\ecommerceSimulator\BancoDeDados\Orders.jsonl"

def loadOffset():
    try:
        with open("../Engine/offset.txt", "r") as f:
            return int(f.read())
    except FileNotFoundError:
        return 0

def salvarOffset(offset):
    with open("../Engine/offset.txt", "w") as f:
        f.write(str(offset))

def loadProcessedOrders():
    try:
        with open("../Engine/processed_orders.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def saveProcessedOrders(processed):
    with open("../Engine/processed_orders.json", "w") as f:
        json.dump(processed, f, indent=4)

def start_consumer():
    processed_orders = loadProcessedOrders()
    offset = loadOffset()
    with open(ORDERS_FILE, "r", encoding="utf-8") as orders:
        while True:
            orders.seek(offset)
            linha = orders.readline()
            if not linha:
                time.sleep(0.5)
                continue
            try:
                evento = json.loads(linha)
            except json.JSONDecodeError as erro:
                print("JSON inválido:", erro)
                offset = orders.tell()
                salvarOffset(offset)
                continue

            if evento.get("event_type") != "ORDER_CREATED":
                offset = orders.tell()
                salvarOffset(offset)
                continue

            order_id = evento["order_id"]
            status = processed_orders.get(order_id)

            if status == "COMPLETED":
                print(f"Pedido {order_id} já processado")
                offset = orders.tell()
                salvarOffset(offset)

                continue

            processed_orders[order_id] = "PROCESSING"
            saveProcessedOrders(processed_orders)

            try:

                payment = Payments(
                    order_id,
                    evento["valor_total"]
                )
                resultado = payment.process_payment()
                print(resultado)
                processed_orders[order_id] = "COMPLETED"
                saveProcessedOrders(processed_orders)
                offset = orders.tell()
                salvarOffset(offset)

            except Exception as erro:
                print("Erro processando pagamento:", erro)
                processed_orders[order_id] = "FAILED"
                saveProcessedOrders(processed_orders)