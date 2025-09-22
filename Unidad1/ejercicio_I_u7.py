#Programa que lista números perfectos en el rango de 1 a 1000

def divisores(n):
    """Dado un valor enterio devuelve la lista de divisores del número"""
    divisor=[]
    for i in range(1, n + 1):
        resto = n % i
        if resto == 0:
            divisor.append(i)
    divisor.pop(-1)
    return divisor
    
def perfecto(n):
    """dado un valor entero determina si es número perfecto. 
    Si lo es regrese el mismo número, sino, regresa 0"""
    list = divisores(n)
    if sum(list) == n:
        return n
    else:
        return 0

lista_perfectos=[]
for num in range(1,1000):
    variable = perfecto(num)
    if variable == num:
        lista_perfectos.append(num)
print(lista_perfectos)