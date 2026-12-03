# %%

# %%
vendas = (150, 230, 180, 90, 310, 250, 120)

maior_200 = 0

maior_venda = max(vendas)
menor_venda = min(vendas)
soma = sum(vendas)
media = soma / len(vendas)

for v in vendas:
    if v > 200:
        maior_200 += 1

print(f"""
Maior venda: {maior_venda}
Menor venda: {menor_venda}
Soma venda: {soma}
Média: {media}
Maior: {maior_200}
""")