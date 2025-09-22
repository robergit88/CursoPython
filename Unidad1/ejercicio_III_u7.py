secreto=6
def adivina(num=0,intento=0):

    if  num == secreto:
        return print(f"Enhorabuena, has acertado el número {secreto}, al intento {intento}")
    else:
        valor = int(input("ingrese un número entero: "))
        intento = intento + 1
        adivina(valor, intento)

adivina()