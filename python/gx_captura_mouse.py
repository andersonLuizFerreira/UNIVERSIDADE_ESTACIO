import tkinter as tk

def atualizar_coordenadas(event):
    x = event.x
    y = event.y
    label_coordenadas["text"] = f"Coordenadas do mouse: X={x}, Y={y}"

def capturar_clic(event):
    x = event.x
    y = event.y
    label_coordenadas["text"] = f"Último clique botão esquerdo: X={x}, Y={y}"

def capturar_clic2(event):
    x = event.x
    y = event.y
    label_coordenadas["text"] = f"Último clique botão direito: X={x}, Y={y}"

# Criando a janela
janela = tk.Tk()
janela.title("Tratamento de Eventos - Coordenadas do Mouse")

# Criando o widget de rótulo
label_coordenadas = tk.Label(janela, text="Mova o mouse sobre a janela para ver as coordenadas")
label_coordenadas.pack(padx=200, pady=100)

# Ligando o evento de movimento do mouse à função
janela.bind("<Motion>", atualizar_coordenadas)

# Ligando o evento de clique do mouse à função
janela.bind("<Button-1>", capturar_clic)

# Ligando o evento de clique do mouse à função
janela.bind("<Button-3>", capturar_clic2)

# Rodando o loop principal
janela.mainloop()