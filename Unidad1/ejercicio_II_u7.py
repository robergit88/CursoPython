#Lambda y map

numeros=[
    [56,13,93,45,18],
    [59,83,16,75,43],
    [49,59,93,83,62],
    [41,72,56,10,87]
]

# def promedio(num_list):
#     return sum(num_list)/len(num_list)
# medias = list(map(promedio,numeros))
# medias = list(map(lambda lista: sum(lista)/len(lista) ,numeros))

print(list(map(lambda lista: sum(lista)/len(lista) ,numeros)))