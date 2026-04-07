import math
num = int(input('Digite um número: '))
num1 = int(input('Digite outro número: '))
if num > num1:
   quadrado = num1 ** 2
   raiz = math.sqrt(num)
   print(f'O quadrado do menor número ({num1}) é {quadrado} e a raiz do maior número ({num}) é {raiz:.2f}')
elif num < num1:
   quadrado = num ** 2
   raiz = math.sqrt(num1)
   print(f'O quadrado do menor número ({num}) é {quadrado} e a raiz do maior número ({num1}) é {raiz:.2f}')