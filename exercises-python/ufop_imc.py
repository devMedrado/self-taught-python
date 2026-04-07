#IMC abaixo de 20 Abaixo do peso  
#IMC de 20 até 25 Peso Normal  
#IMC de 25 até 30 Sobre Peso  
#IMC de 30 até 40 Obeso  
#IMC de 40 e acima Obeso Mórbido  
print('Bem vindo ao medidor de IMC, nos forneça as informãções abaixo para que possamos prosseguir seu diagnóstico.')
altura = float(input('Digite a sua altura (m): '))
peso = float(input("Digite o seu peso (kg): "))
IMC = peso / (altura ** 2)
peso_ideal = 22 * (altura ** 2)
print("-" * 35)
print(f"Seu IMC é: {IMC:.2f}")
if IMC < 18.5:
    print("Você está abaixo do peso ⚠️❗")
elif 18.5 <= IMC < 25:
    print("Você está com um peso normal ✅")
elif 25 <= IMC < 30:
    print("Você está em sobre peso ❗")
elif 30 <= IMC < 40:
    print("Você está obeso ⚠️‼️")
elif IMC >= 40:
    print("Você está com obesidade mórbida ⚠️‼️🚨")
print("-" * 35)
print(f"Seu peso ideal seria aprox.: {peso_ideal:.1f} kg")
if peso > peso_ideal:
    diferenca = peso - peso_ideal
    print(f"Você precisaria eliminar cerca de {diferenca:.1f} kg.")
elif peso < peso_ideal:
    diferenca = peso - peso_ideal
    print(f"Você precisaria ganhar cerca de {diferenca:.1f} kg.")
else:
    print("Você está no peso ideal!")