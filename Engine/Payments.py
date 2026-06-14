import random
import json
from uuid import uuid4
from datetime import datetime, timezone


class Payments:

    def __init__(self, order_id, amount):

        self.order_id = order_id
        self.amount = amount

    def process_payment(self):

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

            "event_type": (
                "PAYMENT_CONFIRMED"
                if approved
                else "PAYMENT_FAILED"
            ),

            "source": "payment_service",

            "payment_id": str(uuid4()),

            "order_id": self.order_id,

            "created_at": datetime.now(
                timezone.utc
            ).isoformat(),

            "payload": {

                "amount": self.amount,

                "payment_method": payment_method,

                "installments": installments,

                "status": (
                    "APPROVED"
                    if approved
                    else "FAILED"
                )
            }
        }

        self.salvar_evento(evento)

        return evento

    def salvar_evento(self, evento):

        with open(r"C:\Users\User\EcommerceSimulator\ecommerceSimulator\BancoDeDados\Payments.jsonl",
                  "a",  encoding="utf-8") as f:

            f.write(json.dumps(evento, ensure_ascii=False) + "\n")