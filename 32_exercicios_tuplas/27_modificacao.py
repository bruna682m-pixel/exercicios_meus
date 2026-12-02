# %%

colours = ("red", "green", "blue"), 
print("Original: ",colours)

lista = list(colours)

lista[1] = "yellow"

tupla = tuple(lista)

print("Modificada:" , tupla)

# %%
colours = ("red", "green", "blue")
print("Original:", colours)

temp = list(colours)
temp[1] = "yellow"
colours_modified = tuple(temp)

print("Modified:", colours_modified)