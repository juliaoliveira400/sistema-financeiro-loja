import customtkinter as ctk
from cadastro_vendas import *
from datetime import datetime
from tkinter import messagebox

def relatorio_financeiro():
    vendas = ler_vendas()
    if not vendas:
        messagebox.showinfo("Relatório Financeiro", "Nenhuma venda registrada.")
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
            continue

    # Janela do relatório
    janela_relatorio = ctk.CTkToplevel()
    janela_relatorio.title("Relatório Financeiro")
    janela_relatorio.geometry("400x250")

    ctk.CTkLabel(janela_relatorio, text="📊 RESUMO FINANCEIRO", font=("Arial", 16, "bold")).pack(pady=10)
    ctk.CTkLabel(janela_relatorio, text=f"💰 Total vendido: R$ {total_vendas:.2f}").pack(pady=5)
    ctk.CTkLabel(janela_relatorio, text=f"📉 Total de custos: R$ {total_custos:.2f}").pack(pady=5)
    ctk.CTkLabel(janela_relatorio, text=f"📈 Lucro total: R$ {total_lucro:.2f}").pack(pady=5)


def relatorio_financeiro_periodico():
    vendas = ler_vendas()

    janela_periodo = ctk.CTkToplevel()
    janela_periodo.title("Relatório Periódico")
    janela_periodo.geometry("400x350")

    # Campos de entrada
    ctk.CTkLabel(janela_periodo, text="Data de INÍCIO (dd/mm/aaaa):").pack(pady=5)
    entrada_inicio = ctk.CTkEntry(janela_periodo, width=200)
    entrada_inicio.pack(pady=5)

    ctk.CTkLabel(janela_periodo, text="Data de FIM (dd/mm/aaaa):").pack(pady=5)
    entrada_fim = ctk.CTkEntry(janela_periodo, width=200)
    entrada_fim.pack(pady=5)

    resultado_label = ctk.CTkLabel(janela_periodo, text="", justify="left")
    resultado_label.pack(pady=20)

    def gerar_relatorio():
        data_inicio_str = entrada_inicio.get()
        data_fim_str = entrada_fim.get()

        try:
            data_inicio = datetime.strptime(data_inicio_str, "%d/%m/%Y")
            data_fim = datetime.strptime(data_fim_str, "%d/%m/%Y")
        except ValueError:
            messagebox.showerror("Erro", "❌ Formato de data inválido. Use DD/MM/AAAA")
            return

        encontrou = False
        total = 0.0
        lucro_total = 0.0
        custo_total = 0.0

        for venda in vendas:
            produto, valor, data_str, custo, lucro = venda
            try:
                data_venda = datetime.strptime(data_str, "%d/%m/%Y")
                if data_inicio <= data_venda <= data_fim:
                    total += float(valor)
                    lucro_total += float(lucro)
                    custo_total += float(custo)
                    encontrou = True
            except ValueError:
                continue

        if encontrou:
            resultado = (f"📆 Relatório de {data_inicio_str} até {data_fim_str}\n\n"
                         f"💰 Total vendido: R$ {total:.2f}\n"
                         f"📉 Total de custos: R$ {custo_total:.2f}\n"
                         f"📈 Lucro total: R$ {lucro_total:.2f}")
            resultado_label.configure(text=resultado, text_color="white")
        else:
            resultado_label.configure(text="Nenhuma venda encontrada nesse período.", text_color="red")

    # Botão gerar
    ctk.CTkButton(janela_periodo, text="Gerar Relatório", command=gerar_relatorio).pack(pady=10)


# --- Exemplo de uso na janela principal ---

