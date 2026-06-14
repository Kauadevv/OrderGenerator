import random
from Engine.Orders import SingleOrder, MultiOrder


""" Factory responsável por centralizar a regra de criação dos pedidos.
Define, com base em uma regra, se o pedido será de item único ou múltiplos itens (70% single e 30% multi).
"""

class OrderFactory:
    @staticmethod
    def criar(cliente_id, produtos):
        if random.random() < 0.7:
            return SingleOrder(cliente_id, produtos[0])
        return MultiOrder(cliente_id, produtos)
