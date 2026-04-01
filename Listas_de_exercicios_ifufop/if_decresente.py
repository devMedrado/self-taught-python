valor1 = int(input("Digite o primeiro valor: "))
valor2 = int(input("Digite o segundo valor: "))
valor3 = int(input("Digite o terceiro valor: "))
if valor1 >= valor2 and valor1 >= valor3:
    maior = valor1
    if valor2 >= valor3:
        meio, menor = valor2, valor3
    else: 
        meio, menor = valor3, valor2
elif valor2 >= valor1 and valor2 >= valor3:
    maior = valor2
    if valor1 >= valor3:
        meio, menor = valor1, valor3
    else:
        meio, menor = valor3, valor1
else: 
    maior = valor3
    if valor1 >= valor2:
        meio, menor = valor1, valor2
    else:
        meio, menor = valor2, valor1
print(f"Ordem: {maior}, {meio}, {menor}")