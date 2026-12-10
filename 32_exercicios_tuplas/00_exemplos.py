# %%
# cria e acessar
aluno = ("Ana", 30, "Medicina", True)

print(aluno[0])
print(aluno[1])
print(aluno[-1])

print(len(aluno))

# slicing

numero = (10, 20, 30, 40, 50, 60)

print(numero[1:4])
print(numero[:3])
print(numero[3:])
print(numero[::-1])

# concatenar, repetir e verificar elementos

a= (1, 2, 3)
b= (4, 5, 6)

completo = a + b
repetido = a * 3

print(completo)
print(repetido)

if 2 in completo:
    print("Número encontrado")

# contar e localizar elementos

numero = (10, 20, 30, 20, 40, 20)

qtd = numero.count(20)
posicao = numero.index(30)

print(qtd)
print(posicao)

# desempacotamento

produto = ("Mouse", 50, 15)

nome, preco, qtd = produto

print(nome)
print(qtd)
print(preco)

alunos = (
    ("Ana", 8.5),
    ("Carlos", 7.0),
    ("Pedro", 9.5)
)

for nome, nota in alunos:
    print(nome, nota)

alunos = (
    ("Ana", (8, 9, 10)),
    ("Carlos", (7, 6, 8)),
    ("Pedro", (9, 10, 9))
)

print(alunos[0])
print(alunos[0][0])
print(alunos[0][1][2])

# calcular infos
notas = (8, 7, 9, 6, 10)

maior = max(notas)
menor = min(notas)
total = sum(notas)
media = total / len(notas)

print(maior)
print(menor)
print(total)
print(media)

# converter e modificar
cores = ("Vermelho", "azul", "verde")

temp = list(cores)

temp[1] = "amarelo"
temp.append("roxo")

cores_modificadas = tuple(temp)

print(cores)
print(cores_modificadas)

# filter

numeros = (5, 12, 8, 20, 3, 15)

maiores = tuple(filter(lambda n: n > 10, numeros))

print(maiores)

# map

numeros = (1, 2, 3, 4, 5)

quadrados = tuple(map(lambda n: n ** 2, numeros))

print(quadrados)

# ordenar sorted e lambda

alunos = (
    ("Ana", 8.5),
    ("Carlos", 6.0),
    ("Pedro", 9.5),
    ("Mariana", 7.0)
)

ordenados = sorted(
    alunos,
    key=lambda item: item[1],
    reverse=True
)

for nome, nota in ordenados:
    print(nome, nota)

# registro com maior valor

produtos = (
    ("mouse", 50),
    ("teclado", 120),
    ("monitor", 800)
)

maior = max(produtos, key=lambda item: item[1])

print("Produto:", maior)
print("Preco:", maior[1])

# zip
nomes = ("Ana", "Carlos", "Pedro")
notas = (8.5, 7.0, 9.5)
 
resultado = tuple(zip(nomes, notas))

print(resultado)

# dict a partir de tuplas
chaves = ("nome", "idade", "cidade")
valores = ("Ana", 30, "São Paulo")

cadastro = dict(zip(chaves, valores))

print(cadastro)

# tuplas com chave de dict

estoque = {
    ("mouse", "perifericos"): 15,
    ("monitor", "eletronico"): 8,
    ("teclado", "perifericos"): 20
}

print(estoque[("mouse", "perifericos")])

for (produto, categorias), quantidade in estoque.items():
    print(produto, categorias, quantidade)

# %%
from collections import namedtuple
# namedtuple
Produto = namedtuple("Produto", ["nome", "preco", "quantidade"])

produtos = (
    Produto("mouse", 50, 15),
    Produto("teclado", 120, 8),
    Produto("monitor", 800, 5)
)

for produto in produtos:
    print(produto.nome)
    print(produto.preco)
    print(produto.quantidade)

# %%
dados = ("Ana", 30, ["Python", "SQL"])

for elemento in dados:
    if isinstance(elemento, str):
        print("é texto:", elemento)

    elif isinstance(elemento, int):
        print("é inteiro:", elemento)

    elif isinstance(elemento, list):
        print("é lista:", elemento)

# modificar elemento interno

dados = ("Ana", [10, 20, 30])

id_antes = id(dados)

dados[1].append(40)

id_depois = id (dados)

print(dados)
print(id_antes == id_depois)

# verificar hash

a = (1, 2, 3)
b = ("ana", 30)

print(hash(a))
print(hash(b))

#tupla não hashable gera erro 
# dados = (1, [2, 3])

# print(hash(dados))

# %%
# medir tamanho
import sys

dados = (10, 20, 30, 40, 50)

tamanho = sys.getsizeof(dados)

print("Tamanho em bytes:", tamanho)

# maior
alunos = (
    ("Ana", (8, 9, 10)),
    ("Carlos", (6, 7, 5)),
    ("Pedro", (9, 10, 8)),
    ("Mariana", (7, 8, 9))
)

resultados = []

for nome, notas in alunos:
    media = sum(notas) / len(notas)

    if media >= 7:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

    resultados.append((nome, media, situacao))

ordenados = sorted(
    resultados,
    key=lambda aluno: aluno[1],
    reverse=True
)

for nome, media, situacao in ordenados:
    print("Aluno:", nome)
    print("Média:", round(media, 2))
    print("Situação:", situacao)
    print()

