from Calculos import receita, custo_total, lucro, ponto_equilibrio
from Graficos import grafico_lucro

def main():
    print("=== Simulador de Gráfico de Mercado ===\n")

    custo_mensal = float(input("Custo mensal: "))

    r_total = 0
    custo_fabricacao_total = 0

    while True:
        print("\nCadastro de Produto")

        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade vendida no mês: "))
        custo_fabricacao = float(input("Custo de Fabricaçao: "))

        r_total += receita(preco, quantidade)
        custo_fabricacao_total += custo_fabricacao * quantidade

        continuar = input("Adicionar outro produto? (s/n): ")
        if continuar.lower() != "s":
            break

    custo_total_loja = custo_mensal + custo_fabricacao
    lucro_total = r_total - custo_total_loja

    print("\n--- Resultados da Loja ---")
    print(f"Receita total: R$ {r_total:.2f}")
    print(f"Custo total: R$ {custo_total_loja:.2f}")
    print(f"Lucro total: R$ {lucro_total:.2f}")
    
    r = r_total
    c = custo_mensal + custo_fabricacao
    l = r - c
 
    opcao = input("\nDeseja visualizar o gráfico? (s/n): ")

    if opcao.lower() == "s":
        grafico_lucro(preco, custo_mensal, custo_fabricacao)
if __name__ == "__main__":
    main()