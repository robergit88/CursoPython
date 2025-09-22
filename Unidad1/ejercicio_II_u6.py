#programa que cuenta cantidad de números pares y cantidad de impares
# en un rango
low= int(input("ingreso un número entero como inicio de un rango: "))
high= int(input("ingreso un número entero como fin de un rango: "))

cantidad_pares=0
cantidad_impares=0
for i in range(low,high + 1 ):
    print(i)
    resto= i % 2
    if resto == 0:
        cantidad_pares = cantidad_pares + 1
    else:
        cantidad_impares = cantidad_impares + 1
print(f"cantidad de números pares {cantidad_pares}\n")
print(f"cantidad de números impares {cantidad_impares}\n")