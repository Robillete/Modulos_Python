"""
RubenLopezperezT9 - Paquete de utilidades para procesamiento de cadenas y conversiones
Autor: Rubén López Pérez
Versión: 1.0.0
"""

from .miscelanecadenas import porcentaje, histograma, cuatrovocales, cesar, descesar
from .conversiones import hexa, octal, romano, romtodec

__version__ = "1.0.0"
__author__ = "Rubén López Pérez"
__email__ = "rubenlp2003@gmail.com"

__all__ = [
    'porcentaje',
    'histograma',
    'cuatrovocales',
    'cesar',
    'descesar',
    'hexa',
    'octal',
    'romano',
    'romtodec'
]
