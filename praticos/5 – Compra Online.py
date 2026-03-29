# Entradas
nome = input("Digite seu nome: ")
valor_compra = float(input("Digite o valor da compra: "))
cupom = float(input("Digite a porcentagem do desconto: "))

# Cálculo do desconto
valor_desconto = valor_compra * (cupom / 100)
total_final = valor_compra - valor_desconto

# Saída
print(f"\nOlá {nome}, sua compra de R$ {valor_compra:.2f} foi confirmada!")
print(f"Foi aplicado um desconto de {cupom}%.")
print(f"O total final ficou em R$ {total_final:.2f}")