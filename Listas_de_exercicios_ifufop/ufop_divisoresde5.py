print("VERIFICA SE O NÚMERO É DIVISOR DE 5")
num = int(input("Digite o número: "))
resposta = num % 5
if resposta == 0:
    print("É divisor")
else:
    print("Não é divisor")