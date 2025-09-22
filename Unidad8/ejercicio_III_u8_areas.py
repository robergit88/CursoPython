"""
Módulo de trabajo con Areas de figuras geométricas
"""

__author__ = "Robert"
__copyright__ = "Módulo de trabajo con Areas de figuras geométricas"
__credits__ = ["Roberto Puma"]
__license__ = "GPL"
__version__ = "0.1"
__email__ = "rpuma@empresa.org"
__status__ = "Desarrollo"

def area_rectangulo(base=0, altura=0):

    """Calcula el área de un rectángulo"""
    area = base * altura
    return area

def area_triangulo(base=0, altura=0):

    """Calcula el área de un triángulo"""
    area = ( base * altura ) / 2
    return area

def area_circulo(radio=0):

    """Calcula el área de un circulo"""
    # area = 3,14 * (radio**2)
    area = (radio**2) * 3.14
    return area