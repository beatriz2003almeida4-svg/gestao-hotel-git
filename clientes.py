clientes = []
def adicionar_cliente(nome):
    if nome in clientes:
        print("Cliente já existe.")
    else:
        clientes.append(nome)
        print("Cliente adicionado com sucesso!")
        
def listar_clientes():
    if not clientes:
        print("Nenhum cliente registado.")
        return
    
    print("Lista de clientes:")
    for cliente in clientes:
        print(cliente)

    print("Total:", len(clientes))


def remover_cliente(nome):
    if nome in clientes:
        clientes.remove(nome)
        print("Cliente removido.")
    else:
        print("Cliente não encontrado.")