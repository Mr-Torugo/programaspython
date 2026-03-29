nome = input("Seu nome: ")
livro = input("Nome do livro: ")
paginas = int(input("Total de páginas: "))
segundos_por_pagina = int(input("Segundos por página: "))

# Cálculo: total de segundos / 3600 para ter em horas
tempo_total_segundos = paginas * segundos_por_pagina
tempo_horas = tempo_total_segundos / 3600

print(f"\n{nome}, você finalizará a leitura do livro {livro}")
print(f"em aproximadamente {tempo_horas:.2f} horas.")