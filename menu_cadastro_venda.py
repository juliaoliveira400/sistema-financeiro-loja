import customtkinter as ctk
from tkinter import messagebox
from cadastro_vendas import *


def abrir_tela_cadastro(janela):
    cadastro_janela = ctk.CTkToplevel(janela)
    cadastro_janela.title("Cadastrar Venda")
    cadastro_janela.geometry("400x400")

    cadastro_janela.transient(janela)

    ctk.CTkLabel(cadastro_janela, text="Nome do Produto:").pack(pady=5)
    entrada_produto = ctk.CTkEntry(cadastro_janela)
    entrada_produto.pack()

    ctk.CTkLabel(cadastro_janela, text="Custo do Produto:").pack(pady=5)
    entrada_custo = ctk.CTkEntry(cadastro_janela)
    entrada_custo.pack()

    ctk.CTkLabel(cadastro_janela, text="Valor da Venda:").pack(pady=5)
    entrada_valor = ctk.CTkEntry(cadastro_janela)
    entrada_valor.pack()

    def salvar_venda():
        try:
            produto = entrada_produto.get()
            custo_produto = float(entrada_custo.get())
            valor = float(entrada_valor.get())
            
            cadastrar_venda(produto,custo_produto,valor)

            messagebox.showinfo("Sucesso", "✅ Produto cadastrado com sucesso!!")
        except ValueError:
            messagebox.showerror("❌ Erro", "insira valores numéricos válidos")

    ctk.CTkButton(cadastro_janela, text="Cadastrar", command=salvar_venda).pack(pady=20)
