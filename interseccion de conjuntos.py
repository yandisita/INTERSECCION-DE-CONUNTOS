
# Definimos dos conjuntos
conjunto_A = {1, 2, 3, 4}
conjunto_B = {3, 4, 5, 6}

# Intersección usando el operador &
interseccion = conjunto_A & conjunto_B

# También se puede usar el método intersection()
interseccion2 = conjunto_A.intersection(conjunto_B)

# Mostrar resultados
print("Conjunto A:", conjunto_A)
print("Conjunto B:", conjunto_B)
print("Intersección (con &):", interseccion)
print("Intersección (con intersection()):", interseccion)

estudiantes_matematicas = {"Ana", "Carlos", "Elena", "David", "María"}
estudiantes_fisica = {"Carlos", "Elena", "Pedro", "Ana", "Luis"}
estudiantes_quimica = {"Elena", "María", "Pedro", "Sofia", "Ana"}

print("Análisis de inscripciones por materia:")
print(f"Matemáticas: {estudiantes_matematicas}")
print(f"Física: {estudiantes_fisica}")
print(f"Química: {estudiantes_quimica}")

print("cojunto de estudiantes que toman todas las materias") 
print(estudiantes_matematicas.intersection(estudiantes_fisica, estudiantes_quimica))
print("conjunto de estudiantes que toman al menos matemáticas o física")
print(estudiantes_matematicas.union(estudiantes_fisica))

















