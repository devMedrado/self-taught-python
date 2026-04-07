palavras = ['Ronaldo', "Arnaldo", "Silas", "Flávio", "Mariana"]
total_de_as = 0
for palavra in palavras:
    total_de_as += palavra.lower().count("a")
print(f'Total de letras "a": {total_de_as}')