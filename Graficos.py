import matplotlib.pyplot as plt
from Calculos import lucro


def grafico_lucro(preco, custo_fixo, custo_variavel):
    quantidades = list(range(0, 101))
    lucros = []

    for q in quantidades:
        l = lucro(preco, q, custo_fixo, custo_variavel)
        lucros.append(l)

    plt.axhline(0)
    plt.plot(quantidades, lucros)

    plt.title("Lucro x Quantidade Vendida")
    plt.xlabel("Quantidade")
    plt.ylabel("Lucro")

    plt.show()