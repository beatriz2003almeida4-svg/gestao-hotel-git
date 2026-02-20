reservas = []

def criar_reserva(nome_cliente, num_quarto):
    reserva = {"cliente": nome_cliente, "quarto": num_quarto}
    reservas.append(reserva)
    print(f"Reserva efetuada: {nome_cliente} no Quarto {num_quarto}")

def cancelar_reserva(nome_cliente):
    global reservas
    reservas = [r for r in reservas if r["cliente"] != nome_cliente]
    print(f"Reserva de {nome_cliente} cancelada.")

def listar_reservas():
    print("\n--- Reservas Atuais ---")
    for r in reservas:
        print(f"Cliente: {r['cliente']} | Quarto: {r['quarto']}")