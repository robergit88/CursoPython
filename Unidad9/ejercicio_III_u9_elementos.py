class Persona:
    """Una persona..."""

    def __init__(self, apellido,nombre,ocupacion,edad):
        self.__apellido  = apellido
        self.__nombre    = nombre
        self.__ocupacion = ocupacion
        self.__edad      = edad
    
    @property
    def apellido(self):
        """Getter apellido"""
        return self.__apellido
    
    @property
    def nombre(self):
        """Getter nombre"""
        return self.__nombre
    
    @property
    def ocupacion(self):
        """Getter ocupacion"""
        return self.__ocupacion
    
    @property
    def edad(self):
        """Getter edad"""
        return self.__edad

    @apellido.setter
    def apellido(self, nuevo):
        self.__apellido = nuevo

    @nombre.setter
    def nombre(self, nuevo):
        self.__nombre = nuevo

    @ocupacion.setter
    def ocupacion(self, nuevo):
        self.__ocupacion = nuevo
    
    @edad.setter
    def edad(self, nuevo):
        self.__edad = nuevo
    
    def __str__(self):
        print("Nombre:", self.nombre)
        print("Apellido:", self.apellido)
        print("Ocupación:", self.ocupacion)
        print("Edad:", self.edad)

trabajadores = []

trabajador_1 = Persona("Noriega", "Manue Antonio", "Dictador de Panamá", 61)
trabajador_2 = Persona("Trujillo Molina", "Rafael Leónidas", "Dictador de República Dominicana", 70)
trabajador_3 = Persona("Videla", "Jorge Rafael", "Dictador de Argentina", 67)
trabajador_4 = Persona("Chávez Frías", "Hugo Rafael", "Dictador de Venezuela", 64)
trabajador_5 = Persona("Somoza García", "Anastasio", "Dictador de Nicaragua", 59)

trabajadores.append(trabajador_1)
trabajadores.append(trabajador_2)
trabajadores.append(trabajador_3)
trabajadores.append(trabajador_4)
trabajadores.append(trabajador_5)

n = len(trabajadores)

print("==========================================")
print("Antes del cambio.....")
print("==========================================")

for i in range(0,n):
    print(trabajadores[i].__str__())

from random import randint

i = randint(0,4)

print("==========================================")
print(F"Trabajador elegido al azar {i}")
print("==========================================")

print("nombre: ", trabajadores[i].nombre)
print("ocupacion: ", trabajadores[i].ocupacion)

nueva_ocupacion = str(input("Ingrese una nueva ocupación para el trabajador elegido: "))
trabajadores[i].ocupacion = nueva_ocupacion

print("==========================================")
print("Después del cambio.....")
print("==========================================")

for i in range(0,n):
    print(trabajadores[i].__str__())