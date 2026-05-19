print("   SISTEMA DE RECARGA ELÉTRICA")
print("")

nomeUser = input("Digite o nome do usuário: ")

while True:
    print("\nTipo de usuário:")
    print("1 - Comum")
    print("2 - Premium")

    tipo = input("Escolha uma opção: ")

    if tipo == "1" or tipo == "2":
        break
    else:
        print("Opção inválida! Tente novamente.")

while True:
    tempo = int(input("\nDigite o tempo de recarga (em minutos): "))

    if tempo > 0:
        break
    else:
        print("O tempo deve ser maior que zero!")

print("\nIniciando sessão de recarga...\n")

energiaTotal = 0

for minuto in range(1, tempo + 1):

    energiaTotal += 0.5

    print(f"Minuto {minuto}: carregando... "
          f"Energia acumulada: {energiaTotal:.1f} kWh")


valorPorKwh = 1.20

if tipo == "2":
    valorPorKwh = valorPorKwh * 0.85

valorTotal = energiaTotal * valorPorKwh

if tipo == "1":
    tipoUsuario = "Comum"
else:
    tipoUsuario = "Premium"

print("      RELATÓRIO DA SESSÃO")
print(" ")

print(f"Usuário: {nomeUser}")
print(f"Tipo de usuário: {tipoUsuario}")
print(f"Tempo de recarga: {tempo} minutos")
print(f"Energia consumida: {energiaTotal:.1f} kWh")
print(f"Valor por kWh: R$ {valorPorKwh:.2f}")
print(f"Valor total: R$ {valorTotal:.2f}")

print("Sessão encerrada com sucesso!")