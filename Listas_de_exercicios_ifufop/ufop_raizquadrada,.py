#Escreva um algoritmo que leia um número e imprima a raiz quadrada  do número caso ele seja positivo ou igual a zero e o quadrado do número caso ele seja  negativo. 
import math
num1 = float(input("Digite um número: "))
if num1 >= 0: 
    raiz = math.sqrt(num1)
    print(f"Raiz: {raiz:.2f}")
else:
    quadrado = num1 ** 2
    print (f"Quadrado: {quadrado:g}")