# Entradas de dados
descricao_meta = input("Descrição da meta: ")
valor_meta = float(input("Valor necessário (R$): "))
salario = float(input("Salário mensal (R$): "))
despesas = float(input("Total de despesas mensais (R$): "))

# 1. Saldo que sobra após pagar as contas
saldo_restante = salario - despesas

# 2. Reserva fixa de 30% do que sobrou
reserva_fixa = saldo_restante * 0.30

# 3. Valor que sobra para a meta após a reserva
valor_disponivel_meta = saldo_restante - reserva_fixa

# 4. Cálculo do prazo (Valor Total / Valor Mensal)
prazo_meses = valor_meta / valor_disponivel_meta

# Exibição dos resultados formatados
print(f"\nMeta: {descricao_meta} (R$ {valor_meta:.2f})")
print(f"Salário: R$ {salario:.2f} - Despesas: R$ {despesas:.2f}")

print(f"\nSaldo após despesas: R$ {saldo_restante:.2f}")
print(f"Reserva fixa (30%): R$ {reserva_fixa:.2f}")
print(f"Valor disponível para a meta: R$ {valor_disponivel_meta:.2f} por mês")
print(f"Prazo estimado para atingir a meta: {prazo_meses:.2f} meses")