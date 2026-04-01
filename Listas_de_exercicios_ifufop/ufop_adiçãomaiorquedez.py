num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
resultado = num1 + num2
if resultado >= 10:
    print(f"A soma dos dois números anteriores é: {resultado:g}")
else:
    print("A soma dos dois números anteriores é menor que 10 portanto não será exibido")