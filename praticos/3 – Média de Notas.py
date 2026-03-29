# Coletando o nome do estudante
nome = input("Digite o nome do(a) estudante: ")

# Coletando as três notas e convertendo para float
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Calculando a média aritmética
media = (nota1 + nota2 + nota3) / 3

# Exibindo o resultado final formatado
print(f"O(A) estudante {nome} ficou com média {media:.1f}")