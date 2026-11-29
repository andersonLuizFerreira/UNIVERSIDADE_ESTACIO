def buscar_maior_elemento(lista):
    """Retorna o maior valor de uma lista não vazia."""
    if not lista:
        raise ValueError("A lista não pode estar vazia.")

    # Iniciar pelo primeiro item também funciona quando todos são negativos.
    maior = lista[0]
    for elemento in lista[1:]:
        if elemento > maior:
            maior = elemento
    return maior

if __name__ == "__main__":
    lista = [90, 10, 60, 30, 45]
    resultado = buscar_maior_elemento(lista)
    print(f"O maior elemento é: {resultado}")
