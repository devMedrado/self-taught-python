print("VAMOS VERIFICAR SE OS NÚMEROS ABAIXO SÃO DIVISIVEIS UM PELO O OUTRO")
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
resposta = num1 % num2
if resposta == 0:
    print("É divisor")
else:
    print("Não é divisor")