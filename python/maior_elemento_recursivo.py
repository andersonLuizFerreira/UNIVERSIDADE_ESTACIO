#Este exercício busca o maior elemento de uma lista de forma recursiva
def buscar_maior_elemento_recursivo(lista, indice=0):
    """Compara o item atual com o maior item do restante da lista."""
    if not lista:
        raise ValueError("A lista não pode estar vazia.")
    if indice < 0 or indice >= len(lista):
        raise IndexError("Índice inicial fora dos limites da lista.")

    # Caso-base: o último elemento é o maior da sublista que só contém ele.
    if indice == len(lista) - 1:
        return lista[indice]

    maior_restante = buscar_maior_elemento_recursivo(lista, indice + 1)
    return max(lista[indice], maior_restante)

if __name__ == "__main__":
    lista = [20, 10, 60, 30, 45]
    resultado = buscar_maior_elemento_recursivo(lista)
    print(f"O maior elemento é: {resultado}")
