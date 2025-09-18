# Definimos dos conjuntos
conjunto_A = {1, 2, 3, 4}
conjunto_B = {3, 4, 5, 6}

# Unión de conjuntos usando el operador |
union = conjunto_A | conjunto_B

# También se puede hacer con el método union()
union2 = conjunto_A.union(conjunto_B)

# Mostrar resultados
print("Conjunto A:", conjunto_A)
print("Conjunto B:", conjunto_B)
print("Unión (con |):", union)
print("Unión (con union()):", union2)
