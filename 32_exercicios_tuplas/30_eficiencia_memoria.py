# %%
import sys

data = range(1_000_000)

data_lista = list(data)
data_tupla = tuple(data)

tamanho_lista = sys.getsizeof(data_lista)
tamanho_tupla = sys.getsizeof(data_tupla)

diferenca = tamanho_lista - tamanho_tupla

print("Tamanho lista:", tamanho_lista)
print("Tamanho tupla: ", tamanho_tupla)
print("Diferença de tamanho: ", diferenca, "bytes")

