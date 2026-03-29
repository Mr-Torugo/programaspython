pista_metros = int(input("Tamanho da pista (metros): "))
voltas = int(input("Quantidade de voltas: "))
tempo_volta_segundos = int(input("Tempo da primeira volta (segundos): "))

# Distância total: (metros * voltas) / 1000 para km
distancia_km = (pista_metros * voltas) / 1000

# Previsão de tempo: (tempo por volta * voltas) / 60 para minutos
tempo_total_minutos = (tempo_volta_segundos * voltas) / 60

print("\nAnálise Preditiva Concluída")
print("--")
print(f"Distância total a ser percorrida: {distancia_km:.2f} km.")
print(f"Previsão de conclusão: {tempo_total_minutos:.1f} minutos.")