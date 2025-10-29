"""
Archivo de pruebas para verificar que los módulos funcionan correctamente
"""

# Pruebas del módulo miscelanecadenas
from miscelanecadenas import porcentaje, histograma, cuatrovocales, cesar, descesar

print("=" * 60)
print("PRUEBAS MÓDULO MISCELANECADENAS")
print("=" * 60)

# Prueba 1: porcentaje
texto1 = "Hola mundo Python programación"
print("\n1. Función porcentaje()")
print(f"Texto: '{texto1}'")
pct_menor, pct_mayor = porcentaje(texto1)
print(f"Porcentaje palabras < 5 caracteres: {pct_menor}%")
print(f"Porcentaje palabras >= 5 caracteres: {pct_mayor}%")

# Prueba 2: histograma
print("\n2. Función histograma()")
texto2 = "Análisis de frecuencia de vocales en esta oración"
print(f"Texto: '{texto2}'")
histograma(texto2)

# Prueba 3: cuatrovocales
print("\n3. Función cuatrovocales()")
texto3 = "educación europeo aeropuerto aéreo idea"
print(f"Texto: '{texto3}'")
print(f"Palabras con 4+ vocales diferentes: {cuatrovocales(texto3)}")

# Prueba 4: cesar
print("\n4. Función cesar()")
texto4 = "Hola Mundo"
cifrado = cesar(texto4)
print(f"Texto original: '{texto4}'")
print(f"Texto cifrado: '{cifrado}'")

# Prueba 5: descesar
print("\n5. Función descesar()")
descifrado = descesar(cifrado)
print(f"Texto cifrado: '{cifrado}'")
print(f"Texto descifrado: '{descifrado}'")

# Pruebas del módulo conversiones
from conversiones import hexa, octal, romano, romtodec

print("\n" + "=" * 60)
print("PRUEBAS MÓDULO CONVERSIONES")
print("=" * 60)

# Prueba 1: hexa
print("\n1. Función hexa()")
num1 = 255
print(f"Decimal: {num1} → Hexadecimal: {hexa(num1)}")

# Prueba 2: octal
print("\n2. Función octal()")
num2 = 64
print(f"Decimal: {num2} → Octal: {octal(num2)}")

# Prueba 3: romano
print("\n3. Función romano()")
num3 = 49
print(f"Decimal: {num3} → Romano: {romano(num3)}")

# Prueba 4: romtodec
print("\n4. Función romtodec()")
romano_num = "XLIX"
print(f"Romano: {romano_num} → Decimal: {romtodec(romano_num)}")

print("\n" + "=" * 60)
print("TODAS LAS PRUEBAS COMPLETADAS")
print("=" * 60)
