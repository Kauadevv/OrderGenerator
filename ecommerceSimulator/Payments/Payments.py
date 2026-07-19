import random
import json
from uuid import uuid4
from datetime import datetime, timezone

PAYMENTS_FILE = r"C:\Users\User\EcommerceSimulator\ecommerceSimulator\BancoDeDados\Payments.jsonl"

class Payments:

    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount

    def payment_exists(self):
        try:
            with open(PAYMENTS_FILE, "r", encoding="utf-8") as f:
                for linha in f:
                    evento = json.loads(linha)

                    if evento.get("order_id") == self.order_id:
                        return evento

        except FileNotFoundError:
            return None

        return None

    def process_payment(self):

        pagamento_existente = self.payment_exists()

        if pagamento_existente:
            print(f"Pagamento já existente para {self.order_id}")
            return pagamento_existente

        approved = random.random() < 0.98

        payment_method = random.choice([
            "PIX",
            "CREDIT_CARD",
            "DEBIT_CARD"
        ])

        installments = 1

        if payment_method == "CREDIT_CARD":
            installments = random.randint(1, 12)

        evento = {
            "event_type": "PAYMENT_CONFIRMED" if approved else "PAYMENT_FAILED",
            "source": "payment_service",
            "payment_id": str(uuid4()),
            "order_id": self.order_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "payload": {
                "amount": self.amount,
                "payment_method": payment_method,
                "installments": installments,
                "status": "APPROVED" if approved else "FAILED"
            }
        }

        self.salvar_evento(evento)

        return evento

    def salvar_evento(self, evento):

        with open(PAYMENTS_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps(evento, ensure_ascii=False) + "\n")