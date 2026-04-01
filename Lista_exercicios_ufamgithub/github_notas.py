while True: 
    nota = int(input("Digite uma nota de 0 a 10: "))
    if 0 <= nota <= 10:
        print("Agradeçemos por sua avaliação!")
        break
    else:
        print("Nota inválida")
        