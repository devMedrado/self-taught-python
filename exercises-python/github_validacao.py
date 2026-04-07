name = input('Name: ')
while len(name) <= 3:
    print('ERROR: Type a name with more than 3 caracteres')
    name = input('Name: ')
age = int(input('Age: '))
while age < 0 or age > 150:
    print('ERROR: Type a age among 0 and 150')
    age = int(input('Age: '))
salary = float(input('Salary: '))
while salary < 0:
    print('ERROR: Type a number greater than 0')
    salary = float(input('Salary: '))
gender = input('Gender(F/M): ')
while gender not in ['f','F', 'm','M']:
    print('ERROR: Type F or M')
    gender = input('Gender (F/M): ')
marital_status = input('Marital Status: ')
while marital_status not in ['Single', 'Married', 'Divorcied', 'Widowed']:
    print('ERROR: Type valid marital status')
    marital_status = input('Marital Status: ')
print(f'Welcome {name}')