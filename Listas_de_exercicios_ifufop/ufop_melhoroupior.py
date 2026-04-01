num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
if num1 > num2:
    maior = num1
    menor = num2
    print(f"O número {maior} é maior que o {menor}")
elif num1 < num2:
    maior = num2
    menor = num1
    print(f"O número {maior} é maior que o {menor}")
elif num1 == num2:
     print("Os dois números são iguais")
else: 
    print("Operação inválida")