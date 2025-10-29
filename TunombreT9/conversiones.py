"""
Módulo conversiones - Funciones para convertir entre sistemas de numeración
"""

def hexa(numero):
    """
    Convierte un número decimal a hexadecimal.
    
    Args:
        numero (int): Número decimal a convertir
    
    Returns:
        str: Número en hexadecimal
    """
    if numero == 0:
        return "0"
    
    digitos = "0123456789ABCDEF"
    hexadecimal = ""
    num = abs(numero)
    
    while num > 0:
        hexadecimal = digitos[num % 16] + hexadecimal
        num //= 16
    
    if numero < 0:
        hexadecimal = "-" + hexadecimal
    
    return hexadecimal


def octal(numero):
    """
    Convierte un número decimal a octal.
    
    Args:
        numero (int): Número decimal a convertir
    
    Returns:
        str: Número en octal
    """
    if numero == 0:
        return "0"
    
    octal_num = ""
    num = abs(numero)
    
    while num > 0:
        octal_num = str(num % 8) + octal_num
        num //= 8
    
    if numero < 0:
        octal_num = "-" + octal_num
    
    return octal_num


def romano(numero):
    """
    Convierte un número decimal a números romanos.
    
    Args:
        numero (int): Número decimal a convertir (1-3999)
    
    Returns:
        str: Número en notación romana
    """
    if numero <= 0 or numero >= 4000:
        return "Número fuera de rango (1-3999)"
    
    valores = [
        (1000, 'M'),
        (900, 'CM'),
        (500, 'D'),
        (400, 'CD'),
        (100, 'C'),
        (90, 'XC'),
        (50, 'L'),
        (40, 'XL'),
        (10, 'X'),
        (9, 'IX'),
        (5, 'V'),
        (4, 'IV'),
        (1, 'I')
    ]
    
    romano_result = ""
    num = numero
    
    for valor, letra in valores:
        while num >= valor:
            romano_result += letra
            num -= valor
    
    return romano_result


def romtodec(romano):
    """
    Convierte un número romano a decimal.
    
    Args:
        romano (str): Número en notación romana
    
    Returns:
        int: Número en decimal
    """
    valores_romanos = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    total = 0
    prev_valor = 0
    
    # Recorrer de derecha a izquierda
    for char in reversed(romano.upper()):
        if char not in valores_romanos:
            return "Carácter inválido en número romano"
        
        valor = valores_romanos[char]
        
        # Si el valor es menor que el anterior, se resta (regla de sustracción)
        if valor < prev_valor:
            total -= valor
        else:
            total += valor
        
        prev_valor = valor
    
    return total
