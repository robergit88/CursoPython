#En unas oposiciones el reparto de aulas se realiza en función de la letra del DNI, 
# así que a partir del numero del DNI debemos calcular la letra y en función de la posición
# de esa letra en la secuencia del algoritmo debe ser enviado a un aula o a otra.

#Para las letras que estén:
#entre la posición 0 y 5 al aula 1
#entre la posición 6 y 11 aula 2
#entre la posición 12 y 17 aula 3
#entre la posición 18 y 22 aula 4
#Paso a paso:

#Paso 1: Solicitamos a usuario el número del DNI.
#Paso 2: Definimos el string que contiene la secuencia de letras utilizadas en el algoritmo: TRWAGMYFPDXBNJZSQVHLCKE.
#Paso 3: Calculamos y guardamos la posición de la letra dentro del string que se calcula obteniendo el resto, 
# módulo o resíduo de dividir el DNI entre 23. El resto varía entre 0, que supone división exacta, y 22.
#Paso 4: Consultamos la palabra para ver el carácter que corresponde.
#Ejemplo si el resto es cero corresponde una T y si es 22 corresponde una E.
#Paso 5: Realizamos todas las comprobaciones para saber en que posición está la letra 
# y en función de esto enviarlo a un aula o a otra

secuencia = 'TRWAGMYFPDXBNJZSQVHLCKE'

indice_1= [0,1,2,3,4,5]
indice_2= [6,7,8,9,10,11]
indice_3= [12,13,14,15,16,17]
indice_4= [18,19,20,21,22]

dni = str(input('ingresar DNI...'))
letra = dni[-1]
pos = secuencia.index(letra)

if pos in indice_1:
    print("toca aula 1")
elif pos in indice_2:
    print("toca aula 2")
elif pos in indice_3:
    print("toca aula 3")
elif pos in indice_4:
    print("toca aula 4")
else:
    print("brutal error!")