# %%
t1 = (1, 2, 3, 4, 5, 6)
t2 = (4, 5, 6, 7, 8, 9)

intersecao = tuple(set(t1) & set(t2))

print("Elementos em comun:" , intersecao)