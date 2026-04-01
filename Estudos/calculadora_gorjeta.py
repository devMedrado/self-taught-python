#Objetivo: Calcular o valor total de uma conta com gorjeta.
valor_conta = float(input("Digite o valor da conta: R$ "))
valor_gorjeta = float(input("Digite o valor da gorjeta: "))
valor_total = valor_gorjeta / 100 * valor_conta + valor_conta
print("valor total: R$", valor_total) 