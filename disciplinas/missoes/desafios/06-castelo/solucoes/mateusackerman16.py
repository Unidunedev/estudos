class Item:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade


def main():
    n = int(input().strip())
    itens = {}
    for _ in range(n):
        nome, quantidade = input().split()
        item = Item(nome, int(quantidade))
        itens[item.nome] = item

    nome, operacao, quantidade = input().split()
    quantidade = int(quantidade)
    item = itens.get(nome)

    if item is None:
        print("Nao encontrado")
    elif operacao == "ADICIONAR":
        item.quantidade += quantidade
        print(f"Estoque: {item.quantidade}")
    elif quantidade > item.quantidade:
        print("Insuficiente")
    else:
        item.quantidade -= quantidade
        print(f"Estoque: {item.quantidade}")


if __name__ == "__main__":
    main()
