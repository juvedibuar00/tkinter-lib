import tkinter as tk

root = tk.Tk()
root.title("Layout Place")
root.geometry("300x200")

# Posicionamento preciso
botao1 = tk.Button(root, text="Botão 1")
botao1.place(x=50, y=50, width=100, height=30)

botao2 = tk.Button(root, text="Botão 2")
botao2.place(x=50, y=100, width=100, height=30)

botao3 = tk.Button(root, text="Botão 3")
botao3.place(x=50, y=150, width=100, height=30)

root.mainloop()