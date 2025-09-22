#Validador de usuario y contraseña
import usuario
import contrasena

correcto=False
while correcto==False:
        nombre=input("Ingrese nombre de usuario: ")
        if usuario.validar_usuario(nombre) == True:
            print("Usuario creado exitosamente")
            correcto=True

while correcto==True:
    contrasenia=input("Ingrese su Password: ")
    if contrasena.validar_contrasena(contrasenia)==True:
        print("Contraseña creada exitosamente")
        correcto=False