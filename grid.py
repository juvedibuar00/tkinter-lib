import tkinter as tk

root = tk.Tk()
root.title("Layout Grid")
root.geometry("300x200")

# Widgets organizados em grade
nome_label = tk.Label(root, text="Nome:")
nome_label.grid(row=0, column=0, padx=5, pady=5, sticky="e")

nome_entry = tk.Entry(root)
nome_entry.grid(row=0, column=1, padx=5, pady=5)

email_label = tk.Label(root, text="Email:")
email_label.grid(row=1, column=0, padx=5, pady=5, sticky="e")

email_entry = tk.Entry(root)
email_entry.grid(row=1, column=1, padx=5, pady=5)

botao = tk.Button(root, text="Enviar")
botao.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()