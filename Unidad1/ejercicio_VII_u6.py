nombres = ["Sheldon Cooper", "Leonard Hofstadter", "Howard Wolowitz", "Rajesh Koothrappali"]
usuarios=[]
long = len(nombres) - 1
i = 0
while i < long:
    name= nombres[i]
    us=name.replace(' ','_')
    usuarios.insert(i,us)
    i +=1
print(usuarios)