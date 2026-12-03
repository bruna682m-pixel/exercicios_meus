# %%
from collections import namedtuple

Trabalhadores = namedtuple("Trabalhadores", ["nome", "funcao", "salario"])

trabalhadores = (
    Trabalhadores("Alice", "Engineering", 95000), 
    Trabalhadores("Bob", "Marketing", 72000),
    Trabalhadores("Charlie", "Engineering", 88000)
)

maior_salario = max(trabalhadores, key=lambda trabalhador: trabalhador.salario)

for trabalhador in trabalhadores:
    print("Nome: ", trabalhador.nome)
    print("Função: ", trabalhador.funcao)
    print("Salário: ", trabalhador.salario)
    print()
    print("Maior salário:", maior_salario)
