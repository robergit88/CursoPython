#Recibir por teclado dos números y determinar si la suma de ambas cifras es un número par o impar.
#Muéstralo en un mensaje

numero_1 = int(input('Ingresar primer número...'))
numero_2 = int(input('Ingresar segundo número...'))
suma = numero_1 + numero_2
resto = suma % 2
if resto == 0:
    print(f'la suma de ambos números es par')
else:
    print(f'la suma de ambos números es impar')
