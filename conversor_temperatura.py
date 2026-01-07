"""
Programa: Conversor de Temperatura
Descripción: Convierte grados Celsius a Fahrenheit y determina si el clima es cálido o frío.
Nombre: Nathalia Teresa Barreiro Castro
Paralelo: "E"
Fecha: 11-01-2026
"""

# Solicitar la temperatura en grados Celsius
temperature_celsius = float(input("Ingrese la temperatura en grados Celsius: "))

# Convertir a Fahrenheit
temperature_fahrenheit = (temperature_celsius * 9 / 5) + 32

# Determinar si la temperatura es cálida
is_warm = temperature_celsius >= 25

# Mostrar resultados
print("Temperatura en Fahrenheit:", temperature_fahrenheit)

if is_warm:
    print("El clima es cálido.")
else:
    print("El clima es frío.")

