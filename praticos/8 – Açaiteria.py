qtd_p = int(input("Quantidade Açaí P: "))
qtd_m = int(input("Quantidade Açaí M: "))
qtd_g = int(input("Quantidade Açaí G: "))
desconto_pct = float(input("Porcentagem do cupom: "))

# Preços fixos
total_bruto = (qtd_p * 13.50) + (qtd_m * 15.00) + (qtd_g * 17.50)

# Aplicando desconto
valor_desconto = total_bruto * (desconto_pct / 100)
total_final = total_bruto - valor_desconto

print("\nSeu pedido foi registrado.")
print(f"- Açaí P: {qtd_p}\n- Açaí M: {qtd_m}\n- Açaí G: {qtd_g}")
print(f"\nDesconto de {desconto_pct:.0f}% aplicado.")
print(f"Total R$ {total_final:.2f}")