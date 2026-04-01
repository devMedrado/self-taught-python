#Calcula impostos e descontos
preco = float(input("Preço original: "))
desconto = float(input("Desconto (%): "))
imposto = float(input("Imposto (%): "))
preco_final = (preco - (preco * desconto / 100)) * (1 + imposto / 100)
print(f"Preço final: R$ {preco_final:.2f}")