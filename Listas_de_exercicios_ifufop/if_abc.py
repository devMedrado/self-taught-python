a = float(input("Digite o valor de A: "))
b = float(input("Digite o valor de B: "))
c = float(input("Digite o valor de C: "))
resposta = a + b
if resposta >= c:
    print(f"Resposta: {resposta:g}") 
else:
    print(f"{c:g} é maior que a soma de A e B, portanto o resultado não sera exibido.")