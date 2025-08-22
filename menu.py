import customtkinter as ctk
from cadastro_vendas import *
from menu_cadastro_venda import * 
from menu_deletar_venda import *
from menu_filtrar_data import *
from menu_editar import *
from menu_relatorio import *

#confguração da aprencia
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

#criação da janela principal
janela = ctk.CTk()
janela.title("Relatório de Vendas")
janela.geometry("700x700")

#chamando as funções
def sair():
    janela.destroy()

#criando os botoes
titulo = ctk.CTkLabel(janela, text="Menu Principal", font=ctk.CTkFont(size=20, weight="bold")) #titulo do botao
titulo.pack(pady=20)

btn1 = ctk.CTkButton(janela, text="Cadastrar Venda", command= lambda: abrir_tela_cadastro(janela))
btn1.pack(pady=10)

btn2 = ctk.CTkButton(janela, text="Deletar Venda", command= abrir_tela_deletar)
btn2.pack(pady=10)

btn3 = ctk.CTkButton(janela, text="Editar Venda", command= tela_editar)
btn3.pack(pady=10)

btn4 = ctk.CTkButton(janela, text="Filtrar por Período", command= lambda: abrir_tela_filtrar(janela))
btn4.pack(pady=10)

btn5 = ctk.CTkButton(janela, text="Relatório Financeiro Total", command=relatorio_financeiro) #falta esse 
btn5.pack(pady=10)

btn6 = ctk.CTkButton(janela, text="Relatório Financeiro Periódico", command=relatorio_financeiro_periodico)#falta esse
btn6.pack(pady=10)

btn7 = ctk.CTkButton(janela, text="Sair", command=sair)
btn7.pack(pady=20)

janela.mainloop()

