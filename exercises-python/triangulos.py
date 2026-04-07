print("Bem vindo ao Verificador de Triângulos, para prosseguir digite o valor dos 3 lados: ")
lado1 = float(input("Lado 1: "))
lado2 = float(input("Lado 2: "))
lado3 = float(input("Lado 3: "))
if lado1 + lado2 > lado3 and lado2 + lado3 > lado1 and lado1 + lado3 > lado2:
    print("É um triângulo!")
else:
    print("Não é um triângulo!")