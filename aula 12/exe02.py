notas = []

while True:
    print("\nMenu de opcões\nAD - Adicionar aluno, C - Consultar nota, R - Remover, M - Mostrar todos alunos, S - Sair")
    
    opcao = input("Escolha uma das opções:").upper()


    if opcao == "AD":
        item = input("Digite o nome para adicionar: ")
        notas.append(item)
        print(f"'{item}' foi adicionado aluno.")

    elif opcao == "AL":
        antigo = input("Digite o nome que deseja alterar: ")
        if antigo in notas:
            novo = input("Digite o novo valor: ")
            indice = notas.index(antigo)
            notas[indice] = novo
            print("Item alterado com sucesso!")
    elif opcao == "R":
        remover = input("Digite o item que deseja remover: ")
        if remover in notas:
            notas.remove(remover)
            print(f"'{remover}' foi removido da notas.")
        else:
            print("Item não encontrado na notas.")
    elif opcao == "M":
        print("notas atual:", notas)
    elif opcao == "S":
        print("Finalizando o programa...")
        break
    else:
            print("Item não encontrado na notas.")     
