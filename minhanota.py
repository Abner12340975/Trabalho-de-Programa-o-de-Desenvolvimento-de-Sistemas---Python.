nome = input("Digite o nome do estudante: ")

soma_notas = 0
quantidade_trimestre = 3
meta_aprovacao = 180  # Evite usar caracteres especiais como 'ç' em nomes de variáveis

for i in range(1, quantidade_trimestre + 1):
    nota = float(input(f"Informe a nota do {i}º periodo: "))
    soma_notas += nota  # AGORA está dentro do laço de repetição

print("-" * 30) # Corrigi para imprimir o traço 30 vezes
print(f"Estudante: {nome}")
print(f"Pontuação Total: {soma_notas}")

if soma_notas >= meta_aprovacao:
    print("Status: APROVADO! Parabéns!!")
else:
    pontos_faltantes = meta_aprovacao - soma_notas
    print("Status: REPROVADO!")
    print(f"Faltaram {pontos_faltantes} pontos para atingir o mínimo de {meta_aprovacao}")