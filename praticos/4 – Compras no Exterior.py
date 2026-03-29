# Entrada do valor em Reais
valor_real = float(input("Digite o valor em R$: "))

# Cotação fixa fornecida pelo exercício
cotacao_dolar = 5.42

# Cálculo da conversão
valor_dolar = valor_real / cotacao_dolar

# Saída formatada
print(f"Valor em real R$ {valor_real:.0f}.") # :.0f para remover casas decimais se for inteiro como no exemplo
print(f"Valor em dólar $ {valor_dolar:.2f}.")