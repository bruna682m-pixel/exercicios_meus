# %%
from collections import namedtuple
total_estoque = 0 

Produtos = namedtuple("Produtos", ["nome", "preco", "qtd"])

produtos = (
    Produtos("Caneta", 2, 20),
    Produtos("Borracha", 1, 12),
    Produtos("Pincel", 6, 2)
)

maior_valor = max(produtos, key=lambda prod: prod.qtd * prod.preco)

for produto in produtos:
    total_estoque = produto.qtd * produto.preco
    print("Nome: ", produto.nome)
    print("preco: ", produto.preco)
    print("Qtd: ", produto.qtd)
    print("valor total estoque: ", total_estoque)

print(maior_valor.nome)
print(maior_valor.qtd * maior_valor.preco)