num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
resultado = num1 + num2
if resultado >= 20:
    resultado = resultado + 8
    print(f"Resultado: {resultado:g}")
elif resultado < 20:
    resultado = resultado - 5
    print(f"Resultado: {resultado:g}")