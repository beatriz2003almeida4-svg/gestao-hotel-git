clientes = []

def adicionar_cliente(nome):
    clientes.append(nome)
    print("Cliente adicionado com sucesso!")

def listar_clientes():
    print("Lista de clientes:")
    for cliente in clientes:
        print(cliente)


def remover_cliente(nome):
    if nome in clientes:
        clientes.remove(nome)
        print("Cliente removido.")
    else:
        print("Cliente não encontrado.")