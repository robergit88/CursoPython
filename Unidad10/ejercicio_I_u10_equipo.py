def leer():
    from os import getcwd
    from io import open
    """raspasar esos datos a un diccionario por si luego los quisiéramos guardar 
    en otro lugar o quisiéramos acceder a ellos a través de clave-valor."""

    archi = open("equipo.txt","r")
    lines = archi.read()
    lines = archi.readlines()
    
    personas=[]
    for i in lines:

        elemento = i.split(";")
        # print(elemento[0],elemento[1],elemento[2],elemento[3])
        persona = dict(
            idPersona = elemento[0],
            Nombre= elemento[1], 
            Apellido= elemento[2], 
            Fecha_nacimiento= elemento[3] 
        )
        personas.append(persona)
    archi.close()
    
    # Se imprimen las personas
    print("idPersona", "Nombre", "Apellido","Fecha nacimiento")
    for elemento in personas:
        print( elemento['idPersona'], 
               elemento['Nombre'], 
               elemento['Apellido'], 
               elemento['Fecha_nacimiento'])

leer()