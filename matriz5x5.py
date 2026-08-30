FILAS = 5
COLUMNAS = 5

matriz = [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]

for i in range(FILAS):
    for j in range(COLUMNAS):
        valor = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))
        matriz[i][j] = valor

print("\nMatriz ingresada:")
for i in range(FILAS):
    for j in range(COLUMNAS):
        print(matriz[i][j], end="\t")
    print()
