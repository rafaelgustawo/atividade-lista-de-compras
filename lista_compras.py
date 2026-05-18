listaDeItens = ['arroz', 'feijao', 'macarrao', 'carne']

while True:

    print('\n===== MENU =====')
    print('1 - Ver lista')
    print('2 - Adicionar item')
    print('3 - Remover item')
    print('4 - Sair')

    try:
        opcaoAtual = int(input('Digite o número da opção: '))
    except ValueError:
        print('Digite apenas números.')
        continue

    if opcaoAtual == 1:
        print('\nLista de compras:')

        if len(listaDeItens) == 0:
            print('A lista está vazia.')
        else:
            for item in listaDeItens:
                print('-', item)

    elif opcaoAtual == 2:
        novoItem = input('Digite o item para adicionar: ').lower()

        if novoItem in listaDeItens:
            print('Esse item já existe na lista.')
        else:
            listaDeItens.append(novoItem)
            print(f'{novoItem} foi adicionado com sucesso.')

    elif opcaoAtual == 3:
        nomeDoItem = input('Digite o nome do item para remover: ').lower()

        if nomeDoItem in listaDeItens:
            listaDeItens.remove(nomeDoItem)
            print(f'{nomeDoItem} foi removido da lista.')
        else:
            print('Item não encontrado.')

    elif opcaoAtual == 4:
        print('Obrigado pela sua compra!')
        break

    else:
        print('Escolha uma opção válida.')