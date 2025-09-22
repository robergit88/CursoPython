from io import open

def archivos():
    numero = int(input('Introduce un numero entero: '))
    archivo = 'Tabla-'+ str(numero) + '.txt'
    file = open(archivo,'w')
    
    for i in range(1,11):
        valor = i * numero
        file.write(str(numero) + 'x' + str(i)+ '=' + str(valor)+'\n')
    file.close()

archivos()