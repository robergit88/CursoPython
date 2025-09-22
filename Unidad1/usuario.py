# Módulo de validacion de nombres usuarios

"""
Módulo de validacion de nombres usuarios
"""

__author__ = "Robert"
__copyright__ = "Módulo de validacion de nombres usuarios"
__credits__ = ["Roberto Puma"]
__license__ = "GPL"
__version__ = "0.1"
__email__ = "rpuma@empresa.org"
__status__ = "Desarrollo"

def validar_usuario(usuario: str):
    """
    1. El nombre de usuario debe contener un mínimo 6 caracteres y un máximo de 12
    2. El nombre de usuario debe ser alfanumérico
    3. Nombre de usuario con menos de 6 caracteres debe imprimir: El nombre de usuario
       debe contener al menos 6 caracteres.
    4. Nombre de usuario con mas de 12 caracteres debe imprimir: 
       El nombre de usuario no puede contener mas de 12 caracteres.
    5. Nombre de usuario con caracteres distintos a los alfanumericos retorna mensaje:
       El nombre de usuario puede contener solo letras y números.
    6. Nombre de usuario valido retorna True
    """
    # usuario = str(input("Ingrese un nombre de usuario:  "))
    
    if len(usuario) not in range(6,12):
        print("El nombre de usuario debe contener un mínimo 6 caracteres y un máximo de 12")
        return False
    
    if len(usuario) < 6:
        print("El nombre de usuario debe contener al menos 6 caracteres")
        return False

    if len(usuario) > 12:
        print("El nombre de usuario no puede contener mas de 12 caracteres")
        return False
    
    if usuario.isalnum() == False:
        print("El nombre de usuario puede contener solo letras y números")
        return False
    
    return True