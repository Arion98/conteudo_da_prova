numeros = []

for i in range(3):
    while True:
        try:
            numero = int(input(f"Digite o {i+1}º número inteiro: "))
            numeros.append(numero)
            break  # sai do while se der tudo certo
        except ValueError:
            print("⚠️ Valor inválido! Digite apenas números inteiros.")

contadorDePares = 0

for numero in numeros:
    if numero % 2 == 0:
            contadorDePares += 1

print("Números digitados",numeros)
print("Quantidade de pares:",contadorDePares)