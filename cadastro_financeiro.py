from cadastro_vendas import *

def relatorio_financeiro():
    vendas = ler_vendas()
    if not vendas:
        print("Nenhuma venda registrada.\n")
        return

    total_vendas = 0.0
    total_custos = 0.0
    total_lucro = 0.0

    for venda in vendas:
        try:
            produto, valor, data, custo, lucro = venda
            total_vendas += float(valor)
            total_custos += float(custo)
            total_lucro += float(lucro)
        except ValueError:
            continue  # Pula se alguma conversão falhar

    print("\n📊 RESUMO FINANCEIRO")
    print(f"💰 Total vendido: R$ {total_vendas:.2f}")
    print(f"📉 Total de custos: R$ {total_custos:.2f}")
    print(f"📈 Lucro total: R$ {total_lucro:.2f}\n")


def relatorio_financeiro_periodico():
    vendas = ler_vendas()
    data_inicio_str = input("Digite a data de INÍCIO (dd/mm/aaaa): ")
    data_fim_str = input("Digite a data de FIM (dd/mm/aaaa): ")
    try:
        data_inicio = datetime.strptime(data_inicio_str, "%d/%m/%Y")
        data_fim = datetime.strptime(data_fim_str, "%d/%m/%Y")
    except ValueError:
        print("❌ Formato de data inválido.\n")
        return
    
    encontrou = False  # Usado para saber se achamos alguma venda no período
    total = 0.0        # Vai acumular o total vendido
    lucro_total = 0.0
    custo_total = 0.0

    print(f"\n📆 Relatório Financeiro de {data_inicio_str} até {data_fim_str}:")

    for venda in vendas:
        produto, valor, data_str, custo, lucro = venda
        try:
            data_venda = datetime.strptime(data_str, "%d/%m/%Y")
            if data_inicio <= data_venda <= data_fim:
                total += float(valor)
                lucro_total += float(lucro)
                custo_total+= float(custo)
                encontrou = True
                
        except ValueError:
         continue  # Se a data estiver mal formatada, simplesmente ignora

    if encontrou:
        print(f"💰 Total vendido: R$ {total:.2f}")
        print(f"📉 Total de custos: R$ {custo_total:.2f}")               
        print(f"📈 Lucro total: R$ {lucro_total:.2f}\n")
    else:
        print("Nenhuma venda encontrada nesse período.\n")
