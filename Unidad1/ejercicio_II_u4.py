#programa que pide una fecha y la muestra
fecha = str(input("Ingrese una fecha con formato 'dd/mm/aaaa': "))
# fecha = str("19/06/2025")

#`dd de <mes> de aaaa`
dia = fecha[:2] #se extrae dia
mes = fecha[3:5] #se extrae mes
año = fecha[6:10] #se extrae año

match mes:
    case "01":
       literal_mes = "enero"
    case "02":
       literal_mes = "febrero"
    case "03":
       literal_mes = "marzo"
    case "04":
       literal_mes = "abril"
    case "05":
       literal_mes = "mayo"
    case "06":
       literal_mes = "junio"
    case "07":
       literal_mes = "julio"
    case "08":
       literal_mes = "agosto"
    case "09":
       literal_mes = "setiembre"
    case "10":
       literal_mes = "octubre"
    case "11":
       literal_mes = "noviembre"
    case "12":
       literal_mes = "diciembre"

print(f"`{ dia } de { literal_mes } de { año }`")
