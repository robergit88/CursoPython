class Estudiante():

    def __init__(self):
        self.nombre = str(input("Cuál es tu nombre: "))
        self.edad = input("Que edad tienes: ")

class Universidad():

    def pediruniversidad (self,estudios, universidad):
        self.estudios = estudios
        self.universidad = universidad

class Estudios (Estudiante, Universidad):
    """Esta tercera clase hereda de forma múltiple de Estudiante y Universidad"""

    def presentarse(self):
       print (f"Soy {self.nombre} tengo {self.edad} años y quiero estudiar {self.estudios} en la universidad {self.universidad}")

Esther = Estudios()#introducimos los datos que nos pide por pantalla, por ejemplo Qué edad tienes: 23, Cuál es tu nombre: Esther García
Esther.pediruniversidad("Teleco", "EUPC de la UCLM")
Esther.presentarse()