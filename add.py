clientes = []

def registar_cliente():
    print("\n--- Registo de Novo Cliente ---")
    nome = input("Digite o nome do cliente: ")
    nif = input("Digite o NIF do cliente: ")
    
    cliente = {"nome": nome, "nif": nif}
    clientes.append(cliente)
    print(f"Cliente {nome} registado com sucesso!")

def listar_clientes():
    print("\n--- Lista de Clientes Registados ---")
    if not clientes:
        print("Nenhum cliente registado.")
    else:
        for i, c in enumerate(clientes, 1):
            print(f"{i}. Nome: {c['nome']} | NIF: {c['nif']}")

def menu_clientes():
    while True:
        print("\n1. Registar Cliente")
        print("2. Listar Clientes")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            registar_cliente()
        elif opcao == "2":
            listar_clientes()
        elif opcao == "3":
            print("A sair do módulo de clientes...")
            break
        else:
            print("Opção inválida!")