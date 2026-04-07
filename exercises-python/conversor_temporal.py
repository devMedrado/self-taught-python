print("Digite 1 para converter horas em dias ou 2 para converter dias em hora")
opcao = input("Digite a opção desejada: ")
if opcao == "1": 
    horas = int(input("Digite o número de horas a serem convertidas: "))
    horas_em_dias = horas / 24
    print(f"{horas} horas em dias são: {horas_em_dias} dias")
elif opcao == "2": 
    dias = int(input("Digite a quantidade de dias a serem convertidos: "))
    dias_em_horas = dias * 24
    print(f"{dias} dias em horas são: {dias_em_horas} horas")
