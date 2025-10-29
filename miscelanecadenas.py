"""
Módulo miscelanecadenas - Funciones para análisis y manipulación de cadenas de texto
"""

def porcentaje(frase, cc=4):
    """
    Retorna el porcentaje de palabras con menos de cc caracteres 
    y el porcentaje de palabras con cc o más caracteres.
    
    Args:
        frase (str): La frase a analizar
        cc (int): Cantidad de caracteres (por defecto 4)
    
    Returns:
        tuple: (porcentaje_menores, porcentaje_mayores_iguales)
    """
    palabras = frase.split()
    
    if len(palabras) == 0:
        return 0, 0
    
    menores = sum(1 for palabra in palabras if len(palabra) < cc)
    mayores_iguales = len(palabras) - menores
    
    pct_menores = (menores / len(palabras)) * 100
    pct_mayores = (mayores_iguales / len(palabras)) * 100
    
    return round(pct_menores, 2), round(pct_mayores, 2)


def histograma(frase):
    """
    Calcula la frecuencia de aparición de las vocales en un texto
    e imprime un histograma descendente.
    
    Args:
        frase (str): El texto a analizar
    """
    vocales = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    
    # Contar frecuencia de vocales (sin importar mayúsculas)
    for char in frase.lower():
        if char in vocales:
            vocales[char] += 1
    
    # Ordenar descendentemente por frecuencia
    vocales_ordenadas = sorted(vocales.items(), key=lambda x: x[1], reverse=True)
    
    # Imprimir histograma
    for vocal, frecuencia in vocales_ordenadas:
        if frecuencia > 0:
            asteriscos = '*' * frecuencia
            print(f"{vocal}  {frecuencia}  {asteriscos}")


def cuatrovocales(frase):
    """
    Cuenta y retorna el número de palabras que tengan 
    al menos cuatro vocales diferentes.
    
    Args:
        frase (str): El texto a analizar
    
    Returns:
        int: Número de palabras con al menos 4 vocales diferentes
    """
    palabras = frase.split()
    contador = 0
    vocales_set = set('aeiouAEIOU')
    
    for palabra in palabras:
        vocales_diferentes = set()
        for char in palabra:
            if char in vocales_set:
                vocales_diferentes.add(char.lower())
        
        if len(vocales_diferentes) >= 4:
            contador += 1
    
    return contador


def cesar(texto):
    """
    Cifra un texto utilizando el cifrado César con 6 espacios de diferencia.
    
    Args:
        texto (str): Texto a cifrar
    
    Returns:
        str: Texto cifrado
    """
    caracteres = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz,.-¿?="
    texto_cifrado = ""
    desplazamiento = 6
    
    for char in texto:
        if char in caracteres:
            indice_actual = caracteres.index(char)
            indice_nuevo = (indice_actual + desplazamiento) % len(caracteres)
            texto_cifrado += caracteres[indice_nuevo]
        else:
            texto_cifrado += char
    
    return texto_cifrado


def descesar(texto):
    """
    Descifra un texto cifrado con la función cesar().
    
    Args:
        texto (str): Texto cifrado
    
    Returns:
        str: Texto descifrado
    """
    caracteres = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZabcdefghijklmnñopqrstuvwxyz,.-¿?="
    texto_descifrado = ""
    desplazamiento = 6
    
    for char in texto:
        if char in caracteres:
            indice_actual = caracteres.index(char)
            indice_nuevo = (indice_actual - desplazamiento) % len(caracteres)
            texto_descifrado += caracteres[indice_nuevo]
        else:
            texto_descifrado += char
    
    return texto_descifrado
