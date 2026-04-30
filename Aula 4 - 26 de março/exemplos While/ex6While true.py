while True:
    opcao = input("Digite uma opção:")
    
    match opcao:
        case "":
            print("Comando vazio... tente novamente")
            continue #volta para o inicio do while
        case "novo":
            print("Novo documento")
        case "salvar":
            print("Documento salvo")
        case "editar":
            print("Editar documento")
        case "sair":
            break
        case _: #default
            print("Opção inválida")