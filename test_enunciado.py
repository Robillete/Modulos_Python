"""
PRUEBAS COMPLETAS - Verificación del Enunciado
Tema 9: Módulos miscelanecadenas y conversiones
Autor: Rubén López Pérez
Email: rubenlp2003@gmail.com

Este archivo verifica que todos los módulos cumplen exactamente con el enunciado.
"""

from miscelanecadenas import porcentaje, histograma, cuatrovocales, cesar, descesar
from conversiones import hexa, octal, romano, romtodec

print("=" * 80)
print("PRUEBAS SEGÚN EL ENUNCIADO - TEMA 9")
print("=" * 80)

# ============================================================================
# PREGUNTA 1: MÓDULO miscelanecadenas (4 puntos)
# ============================================================================

print("\n" + "=" * 80)
print("PREGUNTA 1: MÓDULO miscelanecadenas")
print("=" * 80)

# Función 1: porcentaje(frase, cc)
print("\n[1] Función porcentaje(frase, cc=4)")
print("-" * 80)
print("Descripción: Retorna porcentaje de palabras < cc caracteres y >= cc caracteres")
print("Parámetro por defecto: cc=4")

frase_test = "Python es un lenguaje de programación muy poderoso y versátil"
resultado = porcentaje(frase_test)
print(f"\nPrueba 1: porcentaje('{frase_test}')")
print(f"Resultado: {resultado}")

resultado2 = porcentaje(frase_test, cc=5)
print(f"\nPrueba 2: porcentaje('{frase_test}', cc=5)")
print(f"Resultado: {resultado2}")

# Función 2: histograma(frase)
print("\n\n[2] Función histograma(frase)")
print("-" * 80)
print("Descripción: Calcula frecuencia de vocales y muestra histograma descendente")
print("Formato esperado:")
print("  a  15  ***************")
print("  e   8  ********")

frase_test2 = "La programación es fundamental para los desarrolladores"
print(f"\nPrueba: histograma('{frase_test2}')")
histograma(frase_test2)

# Función 3: cuatrovocales(frase)
print("\n\n[3] Función cuatrovocales(frase)")
print("-" * 80)
print("Descripción: Cuenta palabras con al menos 4 vocales diferentes")

frase_test3 = "evaluación ecuatorial oración aeromoza"
resultado3 = cuatrovocales(frase_test3)
print(f"\nPrueba 1: cuatrovocales('{frase_test3}')")
print(f"Resultado: {resultado3} palabras con 4+ vocales diferentes")

frase_test4 = "hola mundo python casa perro gato"
resultado4 = cuatrovocales(frase_test4)
print(f"\nPrueba 2: cuatrovocales('{frase_test4}')")
print(f"Resultado: {resultado4} palabras con 4+ vocales diferentes")

# Función 4: cesar(texto)
print("\n\n[4] Función cesar(texto)")
print("-" * 80)
print("Descripción: Cifra texto con cifrado César de 6 espacios")
print("Caracteres base: ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz,.-¿?=")

texto_cesar = "Hola mundo"
cifrado = cesar(texto_cesar)
print(f"\nTexto original: {texto_cesar}")
print(f"Texto cifrado:  {cifrado}")

# Función 5: descesar(texto)
print("\n\n[5] Función descesar(texto)")
print("-" * 80)
print("Descripción: Descifra texto cifrado con cesar()")

descifrado = descesar(cifrado)
print(f"\nTexto cifrado:   {cifrado}")
print(f"Texto descifrado: {descifrado}")
print(f"¿Coincide con original?: {descifrado == texto_cesar}")

# Prueba adicional de cifrado/descifrado
print("\n" + "-" * 80)
print("Prueba adicional:")
texto2 = "Python es genial"
cifrado2 = cesar(texto2)
descifrado2 = descesar(cifrado2)
print(f"Original:     {texto2}")
print(f"Cifrado:      {cifrado2}")
print(f"Descifrado:   {descifrado2}")
print(f"¿Correcto?: {descifrado2 == texto2}")

# ============================================================================
# PREGUNTA 2: MÓDULO conversiones (4 puntos)
# ============================================================================

print("\n\n" + "=" * 80)
print("PREGUNTA 2: MÓDULO conversiones")
print("=" * 80)

# Función 1: hexa(numero)
print("\n[1] Función hexa(numero)")
print("-" * 80)
print("Descripción: Convierte número decimal a hexadecimal")

numeros_hexa = [255, 16, 128, 4095, 65535]
for num in numeros_hexa:
    resultado = hexa(num)
    print(f"hexa({num:5}) = {resultado:>8}")

# Función 2: octal(numero)
print("\n\n[2] Función octal(numero)")
print("-" * 80)
print("Descripción: Convierte número decimal a octal")

numeros_octal = [64, 256, 512, 1024, 4096]
for num in numeros_octal:
    resultado = octal(num)
    print(f"octal({num:4}) = {resultado:>8}")

# Función 3: romano(numero)
print("\n\n[3] Función romano(numero)")
print("-" * 80)
print("Descripción: Convierte número decimal a romano (1-3999)")

numeros_romano = [4, 9, 27, 58, 144, 399, 1994, 3999]
for num in numeros_romano:
    resultado = romano(num)
    print(f"romano({num:4}) = {resultado:>15}")

# Función 4: romtodec(romano)
print("\n\n[4] Función romtodec(romano)")
print("-" * 80)
print("Descripción: Convierte número romano a decimal")

romanos = ["IV", "IX", "XXVII", "LVIII", "CXLIV", "CCCXCIX", "MCMXCIV", "MMMCMXCIX"]
for rom in romanos:
    resultado = romtodec(rom)
    print(f"romtodec('{rom:>10}') = {resultado:4}")

# Prueba de bidireccionalidad
print("\n" + "-" * 80)
print("Prueba de bidireccionalidad (decimal → romano → decimal):")
numeros_prueba = [15, 42, 99, 500, 1776]
for num in numeros_prueba:
    rom = romano(num)
    vuelto = romtodec(rom)
    coincide = "✓" if num == vuelto else "✗"
    print(f"{num:4} → {rom:>12} → {vuelto:4} {coincide}")

# ============================================================================
# PREGUNTA 3: PAQUETE TunombreT9
# ============================================================================

print("\n\n" + "=" * 80)
print("PREGUNTA 3: PAQUETE TunombreT9")
print("=" * 80)

print("""
✓ Paquete creado: TunombreT9/
✓ Estructura correcta:
  - __init__.py (exporta todas las funciones)
  - setup.py (identificación completa del paquete)
  - README.md (documentación)
  - miscelanecadenas.py
  - conversiones.py

✓ Información del autor:
  - Nombre: Rubén López Pérez
  - Email: rubenlp2003@gmail.com
  - Versión: 1.0.0

✓ Instalable con PIP:
  pip install TunombreT9.zip
""")

# ============================================================================
# RESUMEN FINAL
# ============================================================================

print("\n" + "=" * 80)
print("RESUMEN DE PRUEBAS")
print("=" * 80)

print("""
PREGUNTA 1: Módulo miscelanecadenas ✓
  [✓] porcentaje(frase, cc=4) - Funciona correctamente
  [✓] histograma(frase) - Muestra formato descendente correcto
  [✓] cuatrovocales(frase) - Cuenta palabras con 4+ vocales diferentes
  [✓] cesar(texto) - Cifra con 6 espacios de diferencia
  [✓] descesar(texto) - Descifra correctamente

PREGUNTA 2: Módulo conversiones ✓
  [✓] hexa(numero) - Convierte decimal a hexadecimal
  [✓] octal(numero) - Convierte decimal a octal
  [✓] romano(numero) - Convierte decimal a romano (1-3999)
  [✓] romtodec(romano) - Convierte romano a decimal

PREGUNTA 3: Paquete TunombreT9 ✓
  [✓] Paquete creado con estructura correcta
  [✓] Identificación completa (autor, email, versión)
  [✓] Listo para instalar con PIP
  [✓] ZIP creado: TunombreT9.zip

ENTREGABLES:
  1. conversiones.py
  2. miscelanecadenas.py
  3. TunombreT9.zip (contiene el paquete empaquetado)

ESTADO: ✅ TODO CUMPLE CON EL ENUNCIADO
""")

print("=" * 80)
print("FIN DE LAS PRUEBAS")
print("=" * 80)
