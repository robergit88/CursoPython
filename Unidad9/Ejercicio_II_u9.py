class Cuenta:
    """Clase padre de una cuenta bancaria"""

    def __init__(self):
        self.titular = str(input("Ingresar datos del titular de la cuenta: "))
        self.total   = float(input("Ingresar cantidad de dinero: "))
    
    def mostrar(self):
        print("Titular:", self.titular)
        print("Saldo:", self.total)

    def tipo(self):
        print("Soy cuenta principal")

class CuentaAhorro(Cuenta):

    """Cuenta hija para cuenta de ahorro"""

    def __init__(self):
        super().__init__()
    
    def mostrar(self):
        return super().mostrar()
    
    def tipo(self):
        print("Soy cuenta de ahorro")

class PlazoFijo(Cuenta):
        def __init__(self):
            super().__init__()
            self.plazo = int(input("Ingresar plazo contable en días: "))
            self.interes = float(input("Ingresar interés contable: "))
        
        def mostrar(self):
            print("Datos del Plazo Fijo:") 
            super().mostrar()
            print("Plazo:", self.plazo) 
            print("Interés:", self.interes)
            print("Interés Total:", self.interesTotal)
        
        def calcularInteres(self):
            self.interesTotal = (self.total * self.interes / 100 ) * self.plazo
        
        def tipo(self):
            print("Soy un plazo fijo")


cuenta = PlazoFijo()
cuenta.calcularInteres()
cuenta.mostrar()
