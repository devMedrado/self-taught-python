print("Bem vindo a calculadora de crescimento populacional!")
popA = int(input("Digite o Valor da População A:" ))
taxaA = float(input("Digite a taxa de crescimento da população A em porcentagem (%):" ))
popB = int(input("Digite o Valor da População B:" ))
taxaB = float(input("Digite a taxa de crescimento da população B em porcentagem (%):" ))
anos = 0 
if popA < popB:
    if taxaA <= taxaB:
        print("B nunca ultrapassará A")
    else:
        while popA < popB:
            popA += popA * (taxaA / 100)
            popB += popB * (taxaB / 100)
            anos += 1
        print(f"Serão necessários {anos} anos para a população A ultrapasse a B. ")
elif popB < popA:
    if taxaB <= taxaA:
        print("B nunca ultrapassará A")
    else:
        while popB < popA:
            popB += popB * (taxaB / 100)
            popA += popA * (taxaA / 100)
            anos += 1
        print(f"Serão necessários {anos} anos para a população B ultrapasse a A. ")
else:
    print("As populações já são iguais")