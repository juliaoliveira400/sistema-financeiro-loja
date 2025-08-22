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
    

def tela_editar():
    janela_editar = ctk.CTkToplevel()
    janela_editar.title("Editar Venda")
    janela_editar.geometry("800x700")

    vendas = ler_vendas()
    checkbox = []

    frame_scroll = ctk.CTkScrollableFrame(janela_editar, width=700, height=350)
    frame_scroll.pack(pady=10)

    for i, venda in enumerate(vendas):
        var = ctk.IntVar()
        checkbox.append(var)
        texto_venda = f"[{i}] Produto: {venda[0]} | Valor: {venda[1]} | Data: {venda[2]} | Custo: {venda[3]} | Lucro: {venda[4]}"
        ctk.CTkCheckBox(frame_scroll, text=texto_venda, variable=var).pack(anchor="w", pady=2)

    label_status = ctk.CTkLabel(janela_editar, text="")
    label_status.pack()

    def editar():
            indices_para_editar = [i for i, var in enumerate(checkbox) if var.get() == 1]
            if not indices_para_editar:
                label_status.configure(text="❌ Nenhuma venda selecionada", text_color="red")
                return
            
  # --- nova janela para edição ---
            janela_campo = ctk.CTkToplevel(janela_editar)
            janela_campo.title("Escolher campo para editar")
            janela_campo.geometry("400x300")

            ctk.CTkLabel(janela_campo, text="O que deseja editar?").pack(pady=10)
            campo_var = ctk.StringVar(value="Produto")
            menu_campo = ctk.CTkOptionMenu(janela_campo, variable=campo_var, values=["Produto", "Valor", "Data", "Custo"])
            menu_campo.pack(pady=10)

            ctk.CTkLabel(janela_campo, text="Digite o novo valor:").pack(pady=10)
            entrada_valor = ctk.CTkEntry(janela_campo, width=300)
            entrada_valor.pack(pady=10)

            def salvar():
                novo_valor = entrada_valor.get()
                campo = campo_var.get()

                for indice in indices_para_editar:
                    if campo == "Produto":
                        vendas[indice][0] = novo_valor
                    elif campo == "Valor":
                        try:
                            vendas[indice][1] = str(float(novo_valor))
                        except ValueError:
                            messagebox.showerror("Erro", "Digite um valor numérico válido.")
                            return
                    elif campo == "Data":
                        try:
                            nova_data = datetime.strptime(novo_valor, "%d/%m/%Y")
                            vendas[indice][2] = nova_data.strftime("%d/%m/%Y")
                        except ValueError:
                            messagebox.showerror("Erro", "Data inválida! Use DD/MM/AAAA.")
                            return
                    elif campo == "Custo":
                        try:
                            vendas[indice][3] = str(float(novo_valor))
                        except ValueError:
                            messagebox.showerror("Erro", "Digite um valor numérico válido.")
                            return

                # salvar no CSV
                with open(ARQUIVO_VENDAS, mode='w', newline='', encoding='utf-8') as arquivo:
                    escritor = csv.writer(arquivo)
                    escritor.writerows(vendas)

                messagebox.showinfo("Sucesso", "Venda(s) editada(s) com sucesso!")
                janela_campo.destroy()
                janela_editar.destroy()

            ctk.CTkButton(janela_campo, text="Salvar Alterações", command=salvar).pack(pady=20)

        # botão principal para abrir edição
    botao_editar = ctk.CTkButton(janela_editar, text="Editar Selecionadas", command=editar)
    botao_editar.pack(pady=20)