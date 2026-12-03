# %%
t = (1, 2, [3, 4, 5])
print("Antes: ", t)

t[2].append(99)
print("Depois: ", t)

print()

# %%
t = (1, 2, [3, 4, 5])
print("Before:", t)
print("Tuple id before:", id(t))

t[2].append(99)

print("After: ", t)
print("Tuple id after: ", id(t))
print("Same object?", id(t) == id(t))