print("Bem vindo a calculadora, digite os números e a operação a ser feita:")
numero1 = float(input("Número 1: "))
operacao = input("Operação: ")
numero2 = float(input("Número 2: "))
#Operações suportadas: +, -, *, /
if operacao == '+':
    resposta = numero1 + numero2
    print(f"Resultado: {resposta:g}")
elif operacao == '-':
    resposta = numero1 - numero2
    print(f"Resultado: {resposta:g}")
elif operacao == '*':
    resposta = numero1 * numero2
    print(f"Resultado: {resposta:g}")
elif operacao == '/':
    resposta = numero1 / numero2
    print(f"Resultado: {resposta:g}")
else:
    print("Operação inválida ⚠️")