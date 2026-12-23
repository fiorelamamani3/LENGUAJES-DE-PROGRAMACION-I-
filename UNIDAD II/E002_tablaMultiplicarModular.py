# Leer un número entero
dato_n = int(input("Ingresa un número entero: "))

# Mostrar la tabla de multiplicar del 1 al 10
print(f"\nTabla de multiplicar del {dato_n}:")
for dato_i in range(1, 11):
    print(f"{dato_n} x {dato_i} = {dato_n * dato_i}")
