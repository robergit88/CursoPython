#Lea la cantidad de Kw que ha consumido una familia teniendo en cuenta que el precio por Kw 0.135€. 
#Si la cantidad es mayor a 700, incremente el precio en 5% para el exceso de Kw sobre 700. 
#Muestre el valor total a pagar

precio_por_kw = 0.135
limite_kw = 700
porcentaje_incremento = 5

kw_consumidos = float(input("ingresar KW consumidos..."))

subtotal = ( kw_consumidos * precio_por_kw )

if kw_consumidos > limite_kw:
    exceso = kw_consumidos - limite_kw
    precio_por_exceso = exceso * ( porcentaje_incremento / 100 ) 
    total = subtotal + precio_por_exceso
    print(f'precio por exceso {precio_por_exceso}€')
    print(f'total a pagar {total}€')
else:
    print(f'total a pagar {subtotal}€')