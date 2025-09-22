#Programa que lee datos de usuario y los almacena en un diccionario.
nombre = input("Introduce tu nombre: ")
edad = input("Introduce tu edad: ") 
direccion = input("Introduce tu direccion: ") 
telefono = input("Introduce tu telefono: ")

dict_usuario = {
    "nombre": nombre,
    "edad": edad,
    "direccion": direccion, 
    "telefono": telefono
}
#Imprime el diccionario
print( "Nombre ", dict_usuario["nombre"], 
      "tiene ", dict_usuario["edad"] + " años, ",
      "vive en ", dict_usuario["direccion"],
      "y su número de teléfono es ", dict_usuario["telefono"])