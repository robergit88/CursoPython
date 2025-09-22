# def probable_execp(numero):
#     """Función que sintácticamente está perfecta
#         pero no lógicamente
#     """

#     if type(numero) is str:
#         raise Exception("El dato introducido debe ser un número")
#     elif numero <0:
#         raise Exception ("El dato introducido debe ser un número positivo")
#     else:
#         numero = float(numero)
#         calculo = numero ** 0.5
#         print(f"La raíz cuadrada del número {numero} es {calculo}")
#     print("Buen día.")

# probable_execp(-4)

def excepcion_basica(a,b):
     
    try:
        resultado = a/b
    except:
        print("Hay un error en los valores de entrada")
#El control sobre la excepción llega hasta aquí
#la función llega hasta aquí
        
# #Aquí hago la llamada a la función
# excepcion_basica(3,"a")
# #El programa llega hasta aquí

# excepcion_basica(3,"a")
# excepcion_basica("a", -90)
excepcion_basica(87, 0)
# excepcion_basica(3,3)
# excepcion_basica(hola, hola)