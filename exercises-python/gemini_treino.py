# ==========================================
# DESAFIOS DE PYTHON: LISTAS E LOOPS
# Instruções: Resolva cada exercício abaixo.
# ==========================================

# 1. O ESTOQUE DE PEÇAS
# Objetivo: Manipular uma lista básica.
# - Crie uma lista chamada 'estoque' com 5 peças de hardware.
# - Adicione uma 6ª peça usando .append().
# - Remova a primeira peça da lista usando 'del'.
# - Imprima o tamanho final da lista usando len().
print("--- Desafio 1 ---")
# ESCREVA SEU CÓDIGO AQUI
estoque = ["GPU", "CPU", "FONTE", "PLACA MÃE"]
estoque.append("SSD")
del estoque [0]
for pecas in estoque:
    print(f"Instalando componente: {pecas}...")
print(f"Tamanho final do estoque: {len(estoque)} itens")
    

# 2. ESCALAÇÃO DO TIME
# Objetivo: Usar o loop 'for' para percorrer e formatar dados.
# - Crie uma lista com o nome de 3 jogadores.
# - Use um loop 'for' para imprimir cada nome com a frase:
#   "O jogador [NOME] está pronto para o jogo!"
print("\n--- Desafio 2 ---")
# ESCREVA SEU CÓDIGO AQUI
jogadores = ["P. Coutinho", "A. Gomez", "Léo Jardim"]
for pronto in jogadores: 
    print(f"O jogador: {pronto} está pronto para o jogo!")


# 3. O LOOP DA SENHA (WHILE)
# Objetivo: Praticar loop infinito controlado e 'break'.
# - Crie um loop 'while True'.
# - Dentro dele, peça para o usuário digitar uma senha usando input().
# - Se a senha for "Vasco", use o 'break' para encerrar o loop e imprimir "Acesso liberado!".
# - Se for qualquer outra coisa, o loop deve continuar pedindo.
print("\n--- Desafio 3 ---")
# ESCREVA SEU CÓDIGO AQUI
while True: 
    senha = input("Digite a senha: ")
    if senha == "Vasco":
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta ⚠️")

# 4. MANIPULAÇÃO AVANÇADA
# Objetivo: Usar índices negativos, continue e inversão.
# - Crie uma lista de números de 1 a 10.
# - Use um loop para imprimir apenas os números ímpares (dica: use 'continue' se o número for par).
# - No final, imprima a lista inteira de trás para frente usando o truque [::-1].
print("\n--- Desafio 4 ---")
# ESCREVA SEU CÓDIGO AQUI
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for n in numeros:
    if n % 2 == 0:
        continue
    else: 
        print(f'Número impar: {n}')