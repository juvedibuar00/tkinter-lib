import tkinter as tk

def calcular():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        operacao = var_operacao.get()
        
        if operacao == "+":
            resultado = num1 + num2
        elif operacao == "-":
            resultado = num1 - num2
        elif operacao == "*":
            resultado = num1 * num2
        elif operacao == "/":
            resultado = num1 / num2 if num2 != 0 else "Erro: Divisão por zero"
        
        label_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        label_resultado.config(text="Erro: Digite números válidos")

root = tk.Tk()
root.title("Calculadora Simples")
root.geometry("300x250")

# Frame para os números
frame_numeros = tk.Frame(root)
frame_numeros.pack(pady=10)

tk.Label(frame_numeros, text="Número 1:").grid(row=0, column=0, padx=5, pady=5)
entrada1 = tk.Entry(frame_numeros)
entrada1.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_numeros, text="Número 2:").grid(row=1, column=0, padx=5, pady=5)
entrada2 = tk.Entry(frame_numeros)
entrada2.grid(row=1, column=1, padx=5, pady=5)

# Frame para as operações
frame_operacoes = tk.Frame(root)
frame_operacoes.pack(pady=10)

var_operacao = tk.StringVar(value="+")

tk.Radiobutton(frame_operacoes, text="+", variable=var_operacao, value="+").pack(side="left")
tk.Radiobutton(frame_operacoes, text="-", variable=var_operacao, value="-").pack(side="left")
tk.Radiobutton(frame_operacoes, text="*", variable=var_operacao, value="*").pack(side="left")
tk.Radiobutton(frame_operacoes, text="/", variable=var_operacao, value="/").pack(side="left")

# Botão calcular
botao_calcular = tk.Button(root, text="Calcular", command=calcular)
botao_calcular.pack(pady=10)

# Label para resultado
label_resultado = tk.Label(root, text="Resultado: ")
label_resultado.pack(pady=10)

root.mainloop()