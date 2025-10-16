import tkinter as tk
from tkinter import ttk, messagebox
import csv

# =========================
# 1️⃣ Criar a janela principal
# =========================
janela = tk.Tk()
janela.title("Formulário Moderno")
janela.geometry("700x450")
janela.configure(bg="#f0f4f8")  # fundo claro moderno

# =========================
# 2️⃣ Variáveis para os campos
# =========================
nome_var = tk.StringVar()
idade_var = tk.StringVar()
genero_var = tk.StringVar()
cidade_var = tk.StringVar()

# =========================
# 3️⃣ Funções
# =========================
def limpar_campos():
    nome_var.set("")
    idade_var.set("")
    genero_var.set("")
    cidade_var.set("")

def adicionar_dados():
    nome = nome_var.get()
    idade = idade_var.get()
    genero = genero_var.get()
    cidade = cidade_var.get()
    
    if nome == "" or idade == "" or genero == "" or cidade == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return

    tabela.insert("", "end", values=(nome, idade, genero, cidade))
    limpar_campos()

def selecionar_linha(event):
    global item_selecionado
    itens = tabela.selection()
    if itens:
        item_selecionado = itens[0]
        valores = tabela.item(item_selecionado, "values")
        nome_var.set(valores[0])
        idade_var.set(valores[1])
        genero_var.set(valores[2])
        cidade_var.set(valores[3])

def editar_dados():
    try:
        valores = (nome_var.get(), idade_var.get(), genero_var.get(), cidade_var.get())
        tabela.item(item_selecionado, values=valores)
        limpar_campos()
    except NameError:
        messagebox.showwarning("Atenção", "Selecione uma linha para editar")

def excluir_dados():
    try:
        tabela.delete(item_selecionado)
        limpar_campos()
    except NameError:
        messagebox.showwarning("Atenção", "Selecione uma linha para excluir")

def exportar_csv():
    dados = [tabela.item(i)["values"] for i in tabela.get_children()]
    if not dados:
        messagebox.showinfo("Info", "Não há dados para exportar!")
        return
    
    with open("dados_formulario.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["Nome", "Idade", "Gênero", "Cidade"])
        escritor.writerows(dados)
    messagebox.showinfo("Sucesso", "Dados exportados para dados_formulario.csv")

# =========================
# 4️⃣ Layout – Campos de entrada
# =========================
# Label Título
titulo = tk.Label(janela, text="Cadastro de Usuários", font=("Arial", 18, "bold"), bg="#f0f4f8", fg="#333")
titulo.grid(row=0, column=0, columnspan=3, pady=15)

# Nome
tk.Label(janela, text="Nome:", bg="#f0f4f8").grid(row=1, column=0, padx=10, pady=5, sticky="e")
tk.Entry(janela, textvariable=nome_var, width=30).grid(row=1, column=1, padx=10, pady=5)

# Idade
tk.Label(janela, text="Idade:", bg="#f0f4f8").grid(row=2, column=0, padx=10, pady=5, sticky="e")
tk.Entry(janela, textvariable=idade_var, width=10).grid(row=2, column=1, padx=10, pady=5, sticky="w")

# Gênero
tk.Label(janela, text="Gênero:", bg="#f0f4f8").grid(row=3, column=0, padx=10, pady=5, sticky="e")
tk.Radiobutton(janela, text="Masculino", variable=genero_var, value="Masculino", bg="#f0f4f8").grid(row=3, column=1, sticky="w")
tk.Radiobutton(janela, text="Feminino", variable=genero_var, value="Feminino", bg="#f0f4f8").grid(row=3, column=1, padx=100, sticky="w")

# Cidade
tk.Label(janela, text="Cidade:", bg="#f0f4f8").grid(row=4, column=0, padx=10, pady=5, sticky="e")
tk.Entry(janela, textvariable=cidade_var, width=20).grid(row=4, column=1, padx=10, pady=5, sticky="w")

# =========================
# 5️⃣ Layout – Botões
# =========================
tk.Button(janela, text="Adicionar", command=adicionar_dados, bg="#4CAF50", fg="white", width=15).grid(row=5, column=0, pady=10)
tk.Button(janela, text="Editar", command=editar_dados, bg="#2196F3", fg="white", width=15).grid(row=5, column=1, pady=10)
tk.Button(janela, text="Excluir", command=excluir_dados, bg="#f44336", fg="white", width=15).grid(row=5, column=2, pady=10)
tk.Button(janela, text="Exportar CSV", command=exportar_csv, bg="#FF9800", fg="white", width=50).grid(row=6, column=0, columnspan=3, pady=10)

# =========================
# 6️⃣ Layout – Tabela de dados
# =========================
colunas = ("Nome", "Idade", "Gênero", "Cidade")
tabela = ttk.Treeview(janela, columns=colunas, show="headings", height=10)
for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=150, anchor="center")
tabela.grid(row=7, column=0, columnspan=3, padx=10, pady=10)

# Selecionar linha
tabela.bind("<<TreeviewSelect>>", selecionar_linha)

# =========================
# 7️⃣ Executar a janela
# =========================
janela.mainloop()
