num = int(input('Digite um número: '))
if num == 5 or num == 200 or num == 400:
    print("Esse número é válido (5, 200 ou 400) ")
elif  500 <= num and num <= 1000:
    print("O número está no intervalo entre 500 e 1000, inclusive")
else:
    print('O número digitado está fora dos escopos do sistema')