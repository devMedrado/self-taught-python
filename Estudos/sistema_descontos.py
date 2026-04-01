#loja da 10% de desconto para compras acima de R$200
#Se o cliente for VIP dá mais 5%
desconto = 10
desconto_vip = 15
preco = float(input("Digite o valor do produto: R$ "))
vip = input("Você é VIP?: ")
if  vip == "sim" and preco >= 200:
    preco_desconto = (preco - (preco * desconto_vip / 100))
    print("Descontos aplicavéis foram detectados!")
    print("Descontos: VIP + COMPRA ACIMA DE R$200 (15% OFF)")
    print(f"Valor total: R${preco_desconto:g}")
elif preco >= 200:
    preco_desconto = (preco - (preco * desconto / 100))
    print("Um desconto aplicavél foi detectados!")
    print("Desconto: COMPRA ACIMA DE R$200 (10% OFF)")
    print(f"Valor total: R${preco_desconto:g}")
else:
    print("Sem descontos aplicavéis!")
    print(f"Valor total: R$ {preco:g}")