# %%
equipe_a = ("Ana", "Carlos", "Pedro", "Lucas")
equipe_b = ("Pedro", "Mariana", "Lucas", "Julia")

intersacao = tuple(set(equipe_a) & set(equipe_b))
apenas_equipe_a = tuple(set(equipe_a) - set(equipe_b))
apenas_equipe_b = tuple(set(equipe_b) - set(equipe_a))
uniao = tuple(set(equipe_a) | set(equipe_b))

print(intersacao)
print(apenas_equipe_a)
print(apenas_equipe_b)
print(uniao)