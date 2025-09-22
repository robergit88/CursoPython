#Diseña un programa que genere un entero al azar entre 1 y 10, 
# te permita introducir números para saber si aciertas dicho número. 
# El programa debe incluir un mensaje de ayuda y un conteo de intentos.

posibles=[7]
intentos=1
valor=int(input("Ingresar un valor entero entre 1 y 10: "))
while valor not in posibles:
    intentos +=1
    print(F"lo siento {valor} no está en la lista...")
    valor=int(input("introduce otro número..."))
print(F"¡Exacto! {valor} si está en la lista y haz realizado {intentos} intentos")