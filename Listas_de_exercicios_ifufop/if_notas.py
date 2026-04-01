idaluno = float(input("Digite seu número de identificação (ID): "))
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
me = float(input("Digite a média dos exercicios: "))
ma = (nota1 + nota2 * 2 + nota3 * 3 + me)/7 
if ma >= 90:
    conceito = "A"
elif ma >= 75:
    conceito = "B"
elif ma >= 60:
    conceito = "C"
elif ma >= 40:
    conceito = "D"
else:
    conceito = "E"
print(f"ID DO ALUNO: {idaluno}")
print(f"MA: {ma:.2f}")
print(f"CONCEITO: {conceito}")
if conceito in ["A", "B", "C"]:
        print("Parabéns, você foi aprovado!")
elif conceito in ["D", "E"]:
        print("infelizmente você foi reprovado.")