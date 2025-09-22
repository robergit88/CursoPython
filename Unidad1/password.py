password = ''
clave = 'py'
while True:
    password = input('Contraseña: ')
    if password == clave:
        print('Estás dentro')
        break
    print('Contraseña incorrecta')