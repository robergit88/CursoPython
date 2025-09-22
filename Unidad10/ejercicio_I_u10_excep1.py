def excep_lista():
    error = False

    lista=["a",2,"3",4,5]
    
    try:
        print(lista[10])
    
    except IndexError as descripcion:
        error = True
        print("IndexError:", descripcion)
        print("Ha intentado acceder a un elemento de la lista no existe")
    except:
        error = True
        print("Ocurrió un error no previsto. ")
    else:
        print("Paso por aquí si todo va bien")
    
    finally:
        print("Ejecutando sentencia finally, despues de todos")
    
    if error:
        print("Hay un error")

excep_lista()

def excep_colores():
     error = False     
     colores= {'rojo':'red','blanco':'white','negro':'black'}

     try:
        print(colores['blue'])
     except:
        error = True        
        print("Error. Se ha intentando acceder a un elemento de diccionario que no existe")
     finally:
        print("Ejecutando sentencia finally, despues de todos")

excep_colores()