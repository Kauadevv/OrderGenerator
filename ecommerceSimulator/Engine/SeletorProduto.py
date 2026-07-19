import json
import random

"""
Responsável por carregar os produtos a partir de uma fonte de dados (no caso o aquivo) e podemos expandir para conectar
em um BD
e fornecer produtos de forma aleatória para simulação de compras
"""

class SeletorProduto:
    def __init__(self, path="data/products.json"):
        self.produtos = self._carregar_produtos(path)

    def _carregar_produtos(self, path):
        with open(path, "r", encoding="utf-8") as f:
            produtos_lista = json.load(f)
        return {p["id"]: p for p in produtos_lista}

    def produto_aleatorio(self):
        return random.choice(list(self.produtos.values()))
