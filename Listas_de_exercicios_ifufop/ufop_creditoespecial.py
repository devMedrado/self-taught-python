saldo_medio = float(input("Digite o saldo médio do último ano: "))
if saldo_medio <= 200:
    valor_credito = 0
elif saldo_medio <= 400:
    valor_credito = saldo_medio * 0.20
elif saldo_medio <= 600:
    valor_credito = saldo_medio * 0.30
else:
    valor_credito = saldo_medio * 0.40
print(f"Saldo médio: R${saldo_medio:.2f}")
print(f"Valor do crédito especial: R${valor_credito:.2f}")