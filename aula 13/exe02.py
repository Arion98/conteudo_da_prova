numeros = []  # lista original
negativos = []  # lista para armazenar os negativos

# Lê 10 números do usuário (pode mudar o range se quiser menos)
for i in range(3):
    while True:
        try:
            numero = int(input(f"Digite o {i+1}º número inteiro: "))
            numeros.append(numero)
            break
        except ValueError:
            print("⚠️ Valor inválido! Digite apenas números inteiros.")

# Filtra os negativos
for n in numeros:
    if n < 0:
        negativos.append(n)

print("\nNúmeros digitados:", numeros)
print("Números negativos:", negativos)
