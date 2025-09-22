#El índice de masa corporal IMC de una persona se calcula con la fórmula:
# IMC = P/T**2 
#en donde P es el peso en Kg. y T es la talla en metros.
#Reciba un valor de P y de T, calcule el IMC y muestre su estado según la siguiente tabla:
#
#----------------------
#IMC	        Estado
#----------------------
# Menos de 18.5	Desnutrido
# 18.5 a 25.5	Peso óptimo
# Más de 25.5	Sobrepreso

peso = float(input('ingresar peso en kg...'))
talla = float(input('ingresar talla en metros...'))
imc = peso / (talla ** 2)
print(f'Su IMC es {imc}')
      
if imc < 18.5:
    print('Desnutrido')
elif imc > 18.5 and imc < 25.5:
    print('peso óptimo')
elif imc > 25.5:
    print('Sobrepreso')
else:
    print('extraterrestre')