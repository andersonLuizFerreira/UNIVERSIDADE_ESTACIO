import tkinter as tk
from tkinter import messagebox

def somar_numeros():
    numeros = ler_numeros()
    if numeros is None:
        return
    num1, num2 = numeros
    resultado = num1 + num2
    messagebox.showinfo("Resultado", f"A soma dos números é: {resultado}")

def comparar_numeros():
    numeros = ler_numeros()
    if numeros is None:
        return
    num1, num2 = numeros
    if num1 > num2:
        messagebox.showinfo("Comparação", f"{num1} é maior que {num2}")
    elif num1 < num2:
        messagebox.showinfo("Comparação", f"{num1} é menor que {num2}")
    else:
        messagebox.showinfo("Comparação", "Os números são iguais")

def ler_numeros():
    """Converte as entradas e apresenta uma mensagem amigável em caso de erro."""
    try:
        return float(entry_num1.get()), float(entry_num2.get())
    except ValueError:
        messagebox.showerror("Entrada inválida", "Digite dois números válidos.")
        return None

# Criando a janela principal
janela = tk.Tk()
janela.title("Calculadora de Soma")

# Criando os widgets
label_num1 = tk.Label(janela, text="Número 1:")
label_num1.grid(row=0, column=0, padx=10, pady=5, sticky="e")

entry_num1 = tk.Entry(janela)
entry_num1.grid(row=0, column=1, padx=10, pady=5)

label_num2 = tk.Label(janela, text="Número 2:")
label_num2.grid(row=1, column=0, padx=10, pady=5, sticky="e")

entry_num2 = tk.Entry(janela)
entry_num2.grid(row=1, column=1, padx=10, pady=5)

botao_somar = tk.Button(janela, text="Somar", command=somar_numeros)
botao_somar.grid(row=2, columnspan=2, padx=10, pady=5)

botao_comparar = tk.Button(janela, text="Comparar", command=comparar_numeros)
botao_comparar.grid(row=3, columnspan=2, padx=10, pady=5)

# Iniciando o loop principal da janela
janela.mainloop()
