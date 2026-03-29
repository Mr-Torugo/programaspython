# Entradas
nome = input("Digite o nome: ")
altura = float(input("Digite a altura (ex: 1.89): "))
peso = float(input("Digite o peso (ex: 94.5): "))

# Cálculo do IMC: peso / (altura * altura)
imc = peso / (altura ** 2)

# Saída com 4 casas decimais conforme o exemplo da imagem
print(f"{nome}, seu IMC é de {imc:.4f}")