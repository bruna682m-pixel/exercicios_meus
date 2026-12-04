# %%
temperaturas = (18, 25, 31, 16, 29, 34, 22, 15, 27)
acima_25 = []
fahrenheit = []

for temp in temperaturas:
    if temp > 25:
        
        acima_25.append(temp)

    f = temp * 1.8 + 32
    fahrenheit.append(f)

tupla_fahrenheit = tuple(fahrenheit)
tupla = tuple(acima_25)

print(tupla)
print(tupla_fahrenheit)
