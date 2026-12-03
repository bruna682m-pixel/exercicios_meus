# %%

numbers = (1, 2, 3, 4, 5, 6)

novos_numeros = tuple(map(lambda numero: numero * numero, numbers))

print(novos_numeros)