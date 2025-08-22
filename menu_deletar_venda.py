# menu_deletar_venda.py
import customtkinter as ctk
import csv

ARQUIVO_VENDAS = "vendas.csv"

def ler_vendas():
    try:
        with open(ARQUIVO_VENDAS, mode='r', newline='', encoding='utf-8') as arquivo:
            return list(csv.reader(arquivo))
    except FileNotFoundError:
        return []

def salvar_vendas(lista):
    with open(ARQUIVO_VENDAS, mode='w', newline='', encoding='utf-8') as arquivo:
        csv.writer(arquivo).writerows(lista)

def abrir_tela_deletar():
    vendas = ler_vendas()
    checkbox_vars = []

    janela_del = ctk.CTkToplevel()
    janela_del.title("Deletar Venda")
    janela_del.geometry("750x500")

    frame_scroll = ctk.CTkScrollableFrame(janela_del, width=700, height=350)
    frame_scroll.pack(pady=10)
    

    # Adiciona as vendas como checkboxes
    for i, venda in enumerate(vendas):
        var = ctk.IntVar()
        checkbox_vars.append(var)
        texto_venda = f"[{i}] Produto: {venda[0]} | Valor: {venda[1]} | Data: {venda[2]} | Custo: {venda[3]} | Lucro: {venda[4]}"
        ctk.CTkCheckBox(frame_scroll, text=texto_venda, variable=var).pack(anchor="w", pady=2)

    label_status = ctk.CTkLabel(janela_del, text="")
    label_status.pack()

    def deletar():
        indices_para_deletar = [i for i, var in enumerate(checkbox_vars) if var.get() == 1]
        if not indices_para_deletar:
            label_status.configure(text="❌ Nenhuma venda selecionada", text_color="red")
            return

        novas_vendas = [venda for i, venda in enumerate(vendas) if i not in indices_para_deletar]
        salvar_vendas(novas_vendas)
        label_status.configure(text="✅ Vendas deletadas com sucesso", text_color="green")

    ctk.CTkButton(janela_del, text="Deletar Selecionadas", command=deletar).pack(pady=10)
