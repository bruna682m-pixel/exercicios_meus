# %%
import json
import copy

alunos = {
    "Ana": {"notas": [8, 9, 7], "turma": "A"},
    "Carlos": {"notas": [5, 6, 4], "turma": "B"},
    "Mariana": {"notas": [9, 10, 8], "turma": "A"},
    "Pedro": {"notas": [6, 7, 5], "turma": "B"},
    "Lucas": {"notas": [10, 9, 10], "turma": "A"},
    "Fernanda": {"notas": [4, 5, 6], "turma": "B"}
}

por_turma = {}
media_notas = {}
soma = 0
agrupando_notas = {}
notas_ordenadas = {}



for chave, valor in alunos.items():
    por_turma.setdefault(valor["turma"], []).append(chave)

    soma = sum(valor["notas"])
    media_notas[chave] = soma / len(valor["notas"])

for chave_media, valor_media in media_notas.items():
    if valor_media >= 7:
        agrupando_notas.setdefault("aprovados", []).append((chave_media, valor_media))
    else:
        agrupando_notas.setdefault("reprovados", []).append((chave_media, valor_media))

notas_ordenadas["aprovados"] = sorted(agrupando_notas["aprovados"], key=lambda item: item[1], reverse=True)
notas_ordenadas["reprovados"] = sorted(agrupando_notas["reprovados"], key=lambda item: item[1], reverse=True)

maior_media = max(media_notas.items(), key=lambda item: item[1])

dados_json = json.dumps(notas_ordenadas)

copia_profunda = copy.deepcopy(notas_ordenadas)

copia_profunda["aprovados"].append(("Caio", 8.5))

print(f"""
Agrupado por turmas: {por_turma}
Média das notas por aluno: {media_notas}
Agrupando por aprovados e reprovados: {agrupando_notas}
Notas ordenados por aprovados e reprovados: {notas_ordenadas}
Aluno com maior média: {maior_media}
Dados ordenados por aprovados e reprovados em json: {dados_json}
Original: {notas_ordenadas}
Copia profunda de ordenados por aprovados e reprovados: {copia_profunda}

""")

