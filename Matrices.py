import numpy as np

print("=== ESCALAR DE MATRICES ===")

A = np.array([[1, 2], [3, 4]])
print("\nEjercicio 1")
print("Matriz A:\n", A)
print("Multiplicar por 2:")
print("Procedimiento: cada elemento * 2")
print("Resultado:\n", 2*A)

B = np.array([[0, -1], [5, 3]])
print("\nEjercicio 2")
print("Matriz B:\n", B)
print("Multiplicar por 3")
print("Resultado:\n", 3*B)

C = np.array([[2, 2], [2, 2]])
print("\nEjercicio 3")
print("Multiplicar por -1")
print("Resultado:\n", -1*C)

print("\n=== SUMA DE MATRICES ===")

A1 = np.array([[1,2],[3,4]])
B1 = np.array([[5,6],[7,8]])
print("\nEjercicio 4")
print("A + B")
print("Procedimiento: sumar elemento a elemento")
print(A1 + B1)

A2 = np.array([[2,0],[1,3]])
B2 = np.array([[4,1],[2,2]])
print("\nEjercicio 5")
print(A2 + B2)

A3 = np.array([[0,0],[0,0]])
B3 = np.array([[1,1],[1,1]])
print("\nEjercicio 6")
print(A3 + B3)

print("\n=== RESTA ===")

print("\nEjercicio 7")
print(A1 - B1)

print("\nEjercicio 8")
print(A2 - B2)

print("\nEjercicio 9")
print(A3 - B3)
