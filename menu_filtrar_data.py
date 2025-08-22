import customtkinter as ctk
from cadastro_vendas import *
import csv
from tkinter import messagebox

ARQUIVO_VENDAS = "vendas.csv"

def ler_vendas():
    try:
        with open(ARQUIVO_VENDAS, mode='r', newline='', encoding='utf-8') as arquivo:
            return list(csv.reader(arquivo))
    except FileNotFoundError:
        return []
    
def abrir_tela_filtrar(janela):

    janela_filtro = ctk.CTkToplevel(janela)
    janela_filtro.title("Filtrar Vendas")
    janela_filtro.geometry("800x750")

    janela_filtro.transient(janela)

    ctk.CTkLabel(janela_filtro, text="Data Inicial: ").pack(pady = 5)
    entrada_data = ctk.CTkEntry(janela_filtro)
    entrada_data.pack()

    ctk.CTkLabel(janela_filtro, text = "Data Final: ").pack(pady = 5)
    final_data = ctk.CTkEntry(janela_filtro)
    final_data.pack()

    frame_resultados = ctk.CTkScrollableFrame(janela_filtro, width=700, height=300)
    frame_resultados.pack(pady=10, padx=10, fill="both", expand=True)



    def filtro():
        for widget in frame_resultados.winfo_children():
            widget.destroy()

        vendas = ler_vendas()

        encontrou = False  # Usado para saber se achamos alguma venda no período
        total = 0.0        # Vai acumular o total vendido
        lucro_total = 0.0

        data_incial = entrada_data.get()
        data_incial_str = datetime.strptime(data_incial, "%d/%m/%Y")

        data_final = final_data.get()
        data_final_str = datetime.strptime(data_final, "%d/%m/%Y")

        for venda in vendas:
                produto, valor, data_str, custo, lucro = venda
                try:
                    data_venda = datetime.strptime(data_str, "%d/%m/%Y")
                    if data_incial_str <= data_venda <= data_final_str:
                        ctk.CTkLabel(frame_resultados, text=  f"- Produto: {produto} | Valor: R$ {valor} | Data: {data_str} | Custo: {custo} | Lucro: {lucro}").pack(pady=5)
                        total += float(valor)
                        lucro_total += float(lucro)
                        encontrou = True
                except ValueError:
                    continue  # Se a data estiver mal formatada, simplesmente ignora

        


        if encontrou:
            ctk.CTkLabel(frame_resultados, text = f"\n💰 Total vendido no período: R$ {total:.2f}\n").pack(pady=5)
            ctk.CTkLabel(frame_resultados, text = f'Total de Lucro no período: R$ {lucro_total:.2f} \n ').pack(pady=5)
        else:
            messagebox.showinfo("Erro", "Nenhuma venda encontrada nesse período.\n")

    ctk.CTkButton(janela_filtro, text="Filtrar", command=filtro, width= 80, height= 50).pack(pady=5)


