posibles=[1,3,9]
valor=int(input("Ingresar un valor entero de 0 a 9..."))
while valor not in posibles:

    print(F"lo siento {valor} no está en la lista...")
    valor=int(input("introduce otro número..."))
print(F"¡Exacto! {valor} si está en la lista")