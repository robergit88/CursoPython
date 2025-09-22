# Módulo de validacion de contraseñas usuarios

"""
Módulo de validacion de contraseñas usuarios
"""

__author__ = "Robert"
__copyright__ = "Módulo de validacion de contraseñas usuarios"
__credits__ = ["Roberto Puma"]
__license__ = "GPL"
__version__ = "0.1"
__email__ = "rpuma@empresa.org"
__status__ = "Desarrollo"

def validar_contrasena(contrasena: str):
    """
    1. La contraseña debe tener al menos 8 caracteres
    """
    
    if len(contrasena) < 8:
        print("La contraseña elegida no es segura")
        return False

    if contrasena.find(" ") > 0 :
        print("La contraseña elegida no es segura")
        return False

    lower_count = 0
    upper_count = 0
    digit_count = 0
    no_alpha_count = 0

    for x in contrasena:
        if x.islower() == True:
            lower_count += 1
        if x.isupper() == True:
            upper_count += 1
        if x.isdigit() == True:
            digit_count += 1
        if x.isalnum() == False:
            no_alpha_count += 1
    
    if lower_count == 0 or upper_count == 0 or digit_count == 0 or no_alpha_count == 0:
        print("La contraseña elegida no es segura")
        return False
    
    return True