altura = float(input("Digite sua altura: "))
sexo = input("Digite seu sexo (f/m): ")
if sexo == "f":
    peso_ideal = (62.1 * altura) - 44.7
    print(f"O seu peso ideal é: {peso_ideal:.2f}kg")
elif sexo == "m":
    peso_ideal = (72.7 * altura) - 58
    print(f"O seu peso ideal é: {peso_ideal:.2f}kg")
#para homens: (72.7 * h) - 58
#para mulheres: (62.1 * h) - 44.7