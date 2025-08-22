import csv
from datetime import datetime

ARQUIVO_VENDAS = "vendas.csv"

vendas = []


def cadastrar_venda(produto,custo_produto,valor):
    
    data = datetime.now().strftime("%d/%m/%Y") #pega a data do dia do cadastro e formata 
    lucro = round(valor - custo_produto, 2)

    venda = {"produto": produto, "valor": valor, "data": data,"custo": custo_produto, "lucro": lucro} #salva o dicionario na lista
    vendas.append(venda)

    with open(ARQUIVO_VENDAS, mode="a", newline="", encoding="utf-8") as arquivo: 
        escritor = csv.writer(arquivo) #cria o escritor de csv
        escritor.writerow([produto, valor, data, custo_produto, lucro]) #define quais dados vao estar na coluna 



def ler_vendas():
    vendas = []
    try:
        with open(ARQUIVO_VENDAS, mode='r', encoding='utf-8') as arquivo:
            leitor = csv.reader(arquivo) #ler o arquivo 
            for linha in leitor:
                vendas.append(linha) #trata cada linha como venda/// salva tudo como se fosse uma coisa só
    except FileNotFoundError:
        pass  # Arquivo ainda não existe
    return vendas



def deletar_venda():
    vendas = ler_vendas()

    if not vendas:
        print("Nenhuma venda cadastrada.\n")
        return

    print("\nVendas cadastradas:")
    for i, venda in enumerate(vendas): # percorre cada indice  das vendas
        print(f"[{i}] Produto: {venda[0]} | Valor: R$ {venda[1]} | Data: {venda[2]} | Custo: {venda[3]} | Lucro: {venda[4]}")

    try:
        indice = int(input("Digite o número da venda que deseja deletar: "))
        if 0 <= indice < len(vendas):
            venda_removida = vendas.pop(indice)
            # Reescrevendo o CSV
            with open(ARQUIVO_VENDAS, mode='w', newline='', encoding='utf-8') as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerows(vendas)
            print(f" \n ✅ Venda '{venda_removida[0]}' removida com sucesso!\n")
        else:
            print("❌ Índice inválido.")
    except ValueError:
        print("❌ Entrada inválida.")




def filtrar_data():
    vendas = ler_vendas()
    if not vendas:
        print("Nenhuma venda registrada.\n")
        return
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

    print(f"\n📆 Vendas de {data_inicio_str} até {data_fim_str}:")

    for venda in vendas:
        produto, valor, data_str, custo, lucro = venda
        try:
            data_venda = datetime.strptime(data_str, "%d/%m/%Y")
            if data_inicio <= data_venda <= data_fim:
                print(f"- Produto: {produto} | Valor: R$ {valor} | Data: {data_str} | Custo: {custo} | Lucro: {lucro}")
                total += float(valor)
                lucro_total += float(lucro)
                encontrou = True
        except ValueError:
         continue  # Se a data estiver mal formatada, simplesmente ignora

    if encontrou:
            print(f"\n💰 Total vendido no período: R$ {total:.2f}\n")
            print(f'Total de Lucro no período: R$ {lucro_total:.2f} \n ')
    else:
             print("Nenhuma venda encontrada nesse período.\n")


def editar_venda():
    vendas = ler_vendas()

    for i, venda in enumerate(vendas):
        print(f'[{i}] Produto: {venda[0]} | Valor: R$ {venda[1]} | Data: {venda[2]} | Custo: {venda[3]} | Lucro: {venda[4]}')

    try:
            editar = int(input("Qual venda você deseja editar? "))
            if 0<=editar<=len(vendas):
                oq_editar = input("O que você deseja editar? \n"
                "[1]Produto \n" 
                "[2]Valor \n"
                "[3]Data \n"
                "[4]Custo \n")

                if oq_editar == "1":
                    novo_nome = input("Digite o Novo Nome: \n")
                    vendas[editar][0] = novo_nome
                elif oq_editar == "2":
                    novo_valor = float(input("Digite o Novo Valor: \n"))
                    vendas[editar][1] = novo_valor
                elif oq_editar == "3":
                    data_str = input("Digite a Nova Data no Formato DD/MM/AAAA: ")
                    nova_data = datetime.strptime(data_str, "%d/%m/%Y")
                    vendas[editar][2] = nova_data.strftime("%d/%m/%Y")
                elif oq_editar == "4":
                    novo_custo = float(input("Digite o Novo Custo: \n"))
                    vendas[editar][3] = novo_custo
                else:
                    print("opção inválida")


    # Reescrevendo o CSV
                with open(ARQUIVO_VENDAS, mode='w', newline='', encoding='utf-8') as arquivo:
                    escritor = csv.writer(arquivo)
                    escritor.writerows(vendas)
                    
    except ValueError:
        print("Número Inválido. Digite novamente")


    

    


