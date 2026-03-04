def receita(preco, quantidade):
    return preco * quantidade


def custo_total(custo_fixo, custo_variavel, quantidade):
    return custo_fixo + (custo_variavel * quantidade)


def lucro(preco, quantidade, custo_fixo, custo_variavel):
    return receita(preco, quantidade) - custo_total(custo_fixo, custo_variavel, quantidade)


def ponto_equilibrio(custo_fixo, preco, custo_variavel):
    if preco <= custo_variavel:
        return None
    return custo_fixo / (preco - custo_variavel)