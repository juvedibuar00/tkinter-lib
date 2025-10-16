import tkinter as tk

janela = tk.Tk()
janela.title("Exemplo Tkinter")
janela.geometry("400x250")  # largura x altura
janela.configure(bg="lightblue")


# Variável que vai armazenar o texto do Entry
nome_var = tk.StringVar()


# Label de Nome
label_nome = tk.Label(janela, text="Nome:", bg="lightblue")
label_nome.grid(row=0, column=0, padx=10, pady=5, sticky="e")


# Caixa de texto (Entry) ligada à variável
caixa_nome = tk.Entry(janela, textvariable=nome_var, width=30)
caixa_nome.grid(row=0, column=1, padx=10, pady=5)



# Label que vai mostrar o que está sendo digitado
label_status = tk.Label(janela, text="", bg="lightblue", fg="blue")
label_status.grid(row=1, column=0, columnspan=2, pady=20)

# Função que atualiza o Label automaticamente
def atualizar_label(*args):
    label_status.config(text=f"Você digitou: {nome_var.get()}")

# Toda vez que a variável mudar, chama a função atualizar_label
nome_var.trace_add("write", atualizar_label)


janela.mainloop()
