numero = float(input("Digite um número: "))
if numero > 0:
    resposta = numero * 2
    print(f"O dobro do número digitado é: {resposta:g}")
elif numero < 0:
     resposta = numero * 3
     print(f"O triplo do número digitado é: {resposta:g}")