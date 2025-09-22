"""
Módulo de trabajo con listas
"""

__author__ = "Robert"
__copyright__ = "Módulo de trabajo con listas"
__credits__ = ["Roberto Puma"]
__license__ = "GPL"
__version__ = "0.1"
__email__ = "rpuma@empresa.org"
__status__ = "Desarrollo"

from random import randint #importamos la funcion de random para enteros

def crear_lista():
    """Crea una lista de 7 elementos de enteros aleatorios"""

    lista=[]
    for x in range(0,7):
        lista.append(randint(0,100))
    return lista

def mostrar_lista(lista):
    """Muestra una lista por pantalla"""
    print(lista)

def ordenar_lista(lista):
    """Ordena una lista"""
    return lista.sort() 
    