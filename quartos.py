quartos = {
    101: "disponivel",
    102: "disponivel",
    103: "ocupado",
    104: "disponivel"
}

def verificar_disponibilidade():
    print("\n--- Estado dos Quartos ---")
    for num, estado in quartos.items():
        print(f"Quarto {num}: {estado}")

def alterar_estado_quarto(num, novo_estado):
    if num in quartos:
        quartos[num] = novo_estado
        print(f"Quarto {num} agora está {novo_estado}.")
    else:
        print("Quarto não encontrado.")