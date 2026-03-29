# Entrada: Quantidade de pessoas
pessoas = int(input("Digite a quantidade de pessoas: "))

# --- Cálculos de Quantidade (em kg) ---
# Multiplicamos o consumo individual pelo número de pessoas e dividimos por 1000 para converter g em kg
qtd_carne = (pessoas * 300) / 1000
qtd_linguica = (pessoas * 200) / 1000
qtd_frango = (pessoas * 150) / 1000

# --- Cálculos de Custo ---
custo_carne = qtd_carne * 50.00
custo_linguica = qtd_linguica * 28.00
custo_frango = qtd_frango * 22.00

# --- Totais ---
custo_total = custo_carne + custo_linguica + custo_frango
contribuicao_individual = custo_total / pessoas

# --- Exibição da Saída ---
print("\nQuantidades:")
print(f"Carne: {qtd_carne:.1f} kg - Linguiça: {qtd_linguica:.1f} kg - Frango: {qtd_frango:.1f} kg")

print("\nCusto total:")
print(f"Carne: R$ {custo_carne:.2f} - Linguiça: R$ {custo_linguica:.2f} - Frango: R$ {custo_frango:.2f}")

print(f"\nCusto total do churrasco: R$ {custo_total:.2f}")
print(f"Cada pessoa deve contribuir com: R$ {contribuicao_individual:.2f}")