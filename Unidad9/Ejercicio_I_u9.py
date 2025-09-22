class Triangulo:

    def __init__(self):
        self.lado_1 = float(input('Ingresar medida lado 1 del triángulo: '))
        self.lado_2 = float(input('Ingresar medida lado 2 del triángulo: '))
        self.lado_3 = float(input('Ingresar medida lado 3 del triángulo: '))
    
    def imprimir_lados(self):
        print(F"Lado 1: {self.lado_1}")
        print(F"Lado 2: {self.lado_2}")
        print(F"Lado 3: {self.lado_3}")

    def imprimir_tipo(self):
        if self.lado_1 == self.lado_2 and self.lado_2 == self.lado_3:
           print("Triángulo equilatero")
        elif ( self.lado_1 == self.lado_2 or self.lado_2 == self.lado_3 or self.lado_1 == self.lado_3 ):
           print("Triángulo isosceles")
        else:
           print("Triángulo escaleno")

    def perimetro(self):
        return (self.lado_1 + self.lado_2 + self.lado_3)

    def area(self):
        from math import sqrt as raiz
        s = self.perimetro() / 2
        valor = raiz(s * ( (s - self.lado_1) * (s - self.lado_2) * (s - self.lado_3)))
        return valor


tri = Triangulo()
tri.imprimir_lados()
tri.imprimir_tipo()
print(F"Perímetro: { tri.perimetro() }")
print(F"Area: { tri.area() }")