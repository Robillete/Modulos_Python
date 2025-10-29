# RubenLopezperezT9

## Descripción

Paquete Python de utilidades que contiene módulos para:
- **miscelanecadenas**: Funciones para análisis y manipulación de cadenas de texto
- **conversiones**: Funciones para conversión entre diferentes sistemas de numeración

## Instalación

```bash
pip install RubenLopezperezT9
```

## Funcionalidades

### Módulo miscelanecadenas

- `porcentaje(frase, cc=4)`: Calcula porcentaje de palabras con menos de cc caracteres
- `histograma(frase)`: Genera histograma de frecuencia de vocales
- `cuatrovocales(frase)`: Cuenta palabras con al menos 4 vocales diferentes
- `cesar(texto)`: Cifra texto con cifrado César (6 espacios)
- `descesar(texto)`: Descifra texto cifrado con César

### Módulo conversiones

- `hexa(numero)`: Convierte decimal a hexadecimal
- `octal(numero)`: Convierte decimal a octal
- `romano(numero)`: Convierte decimal a números romanos
- `romtodec(romano)`: Convierte números romanos a decimal

## Ejemplo de uso

```python
from RubenLopezperezT9 import porcentaje, histograma, hexa, romano

# Usar funciones de miscelanecadenas
texto = "Hola mundo Python"
print(porcentaje(texto))  # Porcentajes de palabras
histograma(texto)  # Histograma de vocales

# Usar funciones de conversiones
print(hexa(255))  # Convertir a hexadecimal
print(romano(49))  # Convertir a número romano
```

## Autor

Rubén López Pérez

Email: rubenlp2003@gmail.com
