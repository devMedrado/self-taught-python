var = float(input("Digite um número: "))
var1 = var % 2
if var1 == 0:
    resultado = var + 5
    print(f"Resultado: {resultado:g}")
elif var1 ==  1:
    resultado = var + 8
    print(f"Resultado: {resultado:g}")