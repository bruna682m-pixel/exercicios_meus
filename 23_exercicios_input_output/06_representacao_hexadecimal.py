# %%

valor = int(input("Digite um valor para calcular seu hexadecimal:"))

hexadecimal = hex(valor)

print("O valor hexadecimal de", valor, "é:", hexadecimal)

# %%
valor = int(input("Digite um valor para calcular seu hexadecimal:"))

hexadecimal = f"{valor:x}"

print(f"O valor hexadecimal de", {valor}, "é:", {hexadecimal})


