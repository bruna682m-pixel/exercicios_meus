# %%
students = (("Alice", 88), ("Bob", 73), ("Charlie", 95), ("Diana", 61))

estudantes_ordenados = tuple(sorted(students, key=lambda item: item[1], reverse=False))

print(estudantes_ordenados)