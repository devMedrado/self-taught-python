print("VERIFICA SE O NÚMERO É DIVISIVEL POR 3 E POR 7")
num = int(input("Digite o número: "))
resposta = num % 3
resposta1 = num % 7
if resposta == 0 and resposta1 == 0:
    print("É divisor")
else:
    print("Não é divisor")