valor = int(input("Valor do produto: R$ "))
print("Escolha o método de pagamento:")
print("Dinheiro: 1 | Cheque: 2 | Crédito: 3")
pagamento = int(input("Método de pagamento: "))
if pagamento == 1 or pagamento == 2:
    desconto = 10
    valortotal = (valor - (valor * desconto / 100)) 
    print(f"Valor total: R${valortotal:.2f} (10% OFF)")
if pagamento == 3:
    print("A vista: 1 | Em 2x sem juros: 2 | Em 3x com 10% de juros: 3")
    opcao = input("Método de pagamento: ")
    if opcao == "1":
        descontocredito = 15
        valortotal = (valor - (valor * descontocredito / 100)) 
        print(f"Valor total: R${valortotal:.2f} (15% OFF)")
    elif opcao == "2":
        descontocredito = 10
        valortotal = (valor - (valor * descontocredito / 100)) 
        print(f"Valor total: R${valortotal:.2f} (10% OFF)")
    elif opcao == "3":
        juros = 10
        valortotal = (valor + (valor * juros / 100)) 
        print(f"Valor total: R${valortotal:.2f} (+10% JUROS)")
else:
    print("Opção inválida.")