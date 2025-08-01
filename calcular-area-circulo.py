

import math

# Pasa 1: Solicitar al usuario que ingrese el radio del círculo.

radio = float(input("Por favor ingrese el radio del círculo: "))

# Paso 2: Calcular el área del círculo utilizando la fórmula = π * radio^2

area = math.pi * (radio**2)

# Paso 3: Mostrar al usuario el area calculada

print("El area del círculo con radio", radio, "es: ", area )
