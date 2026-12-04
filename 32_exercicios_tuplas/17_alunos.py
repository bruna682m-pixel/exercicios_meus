# %%
maior_7 = []
tupla_maior_7 = ()

alunos = (
    ("Ana", 8.5),
    ("Carlos", 6.0),
    ("Pedro", 9.5),
    ("Mariana", 7.0),
    ("Lucas", 5.5)
)

notas_ordenadas = tuple(sorted(alunos, key=lambda item: item[1], reverse=True))

for aluno, nota in alunos:
    if nota >= 7:
        maior_7.append(aluno)
        
tupla_maior_7 = tuple(maior_7)

maior_media = max(alunos, key=lambda item: item[1])


print(notas_ordenadas)
print(tupla_maior_7)
print(maior_media)