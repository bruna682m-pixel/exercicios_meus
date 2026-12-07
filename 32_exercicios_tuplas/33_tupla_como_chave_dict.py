# %%
estoque = {    ("Mouse", "Periférico"): 15,    ("Monitor", "Eletrônico"): 8,    ("Teclado", "Periférico"): 20,    ("Webcam", "Eletrônico"): 12}
soma = 0
total_categorias = {}

qtd = estoque[("Mouse", "Periférico")]

for (produto, categoria), qtd in estoque.items():
    print("Produto:", produto)
    print("Categoria:", categoria)
    print("Quantidade:", qtd)

    soma += qtd

    if categoria not in total_categorias:
        total_categorias[categoria] = qtd
    else:
        total_categorias[categoria] += qtd

maior_valor = max(total_categorias, key=lambda chave: total_categorias[chave])


print(qtd)
print(soma)
print(total_categorias)
print(maior_valor)