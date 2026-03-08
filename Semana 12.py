asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

print("=== SALA DE CINE ===")
print("Estado inicial de la sala (0 = libre, 1 = reservado):")
for fila in asientos:
    for asiento in fila:
        print(asiento, end=" ")
    print()  

print("\n--- Reservar un asiento ---")
fila = int(input("Ingrese el número de fila (0 a 2): "))
columna = int(input("Ingrese el número de columna (0 a 3): "))

if 0 <= fila <= 2 and 0 <= columna <= 3:
    asientos[fila][columna] = 1
    print("¡Asiento reservado con éxito!")
else:
    print("Error: fila o columna fuera de rango.")

print("\nEstado final de la sala:")
for fila in asientos:
    for asiento in fila:
        print(asiento, end=" ")
    print()