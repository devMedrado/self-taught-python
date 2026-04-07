while True:
    name = input('Name: ')
    password = (input('Password: '))
    if password == name:
        print('Type a password different from your username ')
    else:
        break
print('Acess success')