"""
Ejecutor de módulo de trabajo con listas
"""

__author__ = "Robert"
__copyright__ = "Programa ejecutor de módulo de trabajo con listas"
__credits__ = ["Roberto Puma"]
__license__ = "GPL"
__version__ = "0.1"
__email__ = "rpuma@empresa.org"
__status__ = "Desarrollo"

import ejercicio_I_u8_modulo

crear   = ejercicio_I_u8_modulo.crear_lista 
mostrar = ejercicio_I_u8_modulo.mostrar_lista 
ordenar = ejercicio_I_u8_modulo.ordenar_lista

lista = crear()
mostrar(lista)
ordenar(lista)
mostrar(lista)