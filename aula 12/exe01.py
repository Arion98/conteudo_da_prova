lista = []

while True:
    print("\nMenu de opcões\nAD - Adicionar, AL - Alterar, R - Remover, M - Mostrar lista, S - Sair")
    
    opcao = input("Escolha uma das opções:").upper()


    if opcao == "AD":
        item = input("Digite o item para adicionar: ")
        lista.append(item)
        print(f"'{item}' foi adicionado à lista.")

    elif opcao == "AL":
        antigo = input("Digite o item que deseja alterar: ")
        if antigo in lista:
            novo = input("Digite o novo valor: ")
            indice = lista.index(antigo)
            lista[indice] = novo
            print("Item alterado com sucesso!")
    elif opcao == "R":
        remover = input("Digite o item que deseja remover: ")
        if remover in lista:
            lista.remove(remover)
            print(f"'{remover}' foi removido da lista.")
        else:
            print("Item não encontrado na lista.")
    elif opcao == "M":
        print("Lista atual:", lista)
    elif opcao == "S":
        print("Finalizando o programa...")
        break
    else:
            print("Item não encontrado na lista.")     
