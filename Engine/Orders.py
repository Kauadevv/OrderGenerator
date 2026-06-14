"""
Classes de domínio que representam pedidos de item único e múltiplos itens.
A decisão de qual classe instanciar é responsabilidade da OrderFactory.
"""


class Order:
    def __init__(self, cliente_id):
        self.cliente_id = cliente_id
        self.itens = []


class SingleOrder(Order):
    def __init__(self, cliente_id, produto):
        super().__init__(cliente_id)
        self.itens.append(produto)


class MultiOrder(Order):
    def __init__(self, cliente_id, produtos):
        super().__init__(cliente_id)
        self.itens.extend(produtos)

