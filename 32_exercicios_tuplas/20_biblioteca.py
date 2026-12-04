# %%
antes_1900 = []
tupla_antes_1900 = []
agrupando_autores = {}

livros = (
    ("Dom Casmurro", "Machado de Assis", 1899),
    ("O Cortiço", "Aluísio Azevedo", 1890),
    ("A Hora da Estrela", "Clarice Lispector", 1977),
    ("Memórias Póstumas de Brás Cubas", "Machado de Assis", 1881)
)

for livro, autor, ano in livros:
    if ano < 1900:
        antes_1900.append(livro)

    agrupando_autores.setdefault(autor, []).append(livro)

tupla_antes_1900 = tuple(antes_1900)

for autor_agrupado, lista_livros in agrupando_autores.items():
    print(autor_agrupado, len(lista_livros))

print(tupla_antes_1900)
print(agrupando_autores)
