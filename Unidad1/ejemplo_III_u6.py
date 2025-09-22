import random

x=random.randint(1,6)
intentos=0
while x != 6:
    intentos += 1
    x=random.randint(1,6)
print(F"Cantidad de intentos hasta que ha salido el 6 es de {intentos}..")