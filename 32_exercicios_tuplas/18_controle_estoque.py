# %%
from collections import namedtuple
soma = 0
qtd_preco = 0

Produtos = namedtuple("Produtos", ["nome", "qtd", "preco"])

produtos = (
    Produtos("Mouse", 15, 50),
    Produtos("Teclado", 8, 120),
    Produtos("Monitor", 5, 800),
    Produtos("Fone", 20, 75)
)

maior_valor = max(produtos, key=lambda prod: prod.qtd * prod.preco)

for produto in produtos:
    qtd_preco = produto.qtd * produto.preco
    soma += produto.qtd
    print("Nome:", produto.nome)
    print("Qtd:", produto.qtd)
    print("Preço:", produto.preco)
    print("Valor total:", qtd_preco)


print("Produto com maior valor:", maior_valor.nome)
print("Valor em estoque:", maior_valor.qtd * maior_valor.preco)

