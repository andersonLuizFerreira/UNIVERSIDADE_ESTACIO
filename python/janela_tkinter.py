"""Exemplo didático de criação de uma janela com Tkinter."""

from pathlib import Path
import tkinter as tk


def clicar():
    """Atualiza o rótulo quando o botão é pressionado."""
    texto.config(text="Botão pressionado")


janela_principal = tk.Tk()
janela_principal.title("Exemplo Tkinter")

texto = tk.Label(janela_principal, text="Minha janela exibida")
texto.pack(padx=20, pady=10)

# A imagem é opcional: o exemplo continua funcionando se o arquivo não existir.
caminho_logo = Path(__file__).with_name("logoEstacio.gif")
if caminho_logo.exists():
    imagem_logo = tk.PhotoImage(file=caminho_logo)
    logo = tk.Label(janela_principal, image=imagem_logo)
    logo.pack()

botao = tk.Button(janela_principal, text="Clique aqui", command=clicar)
botao.pack(pady=10)

janela_principal.mainloop()
