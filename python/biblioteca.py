class Livro:
    """Armazena os dados básicos de um livro."""
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
class Biblioteca:
    """Mantém uma coleção de livros em memória."""
    def __init__(self, nome):
        self.nome = nome
        self.livros = []
    
    def adicionar_livro(self, livro):
        self.livros.append(livro)
        print(f'Livro "{livro.titulo}" adicionado à biblioteca "{self.nome}".')
    

    
    def remover_livro(self, isbn):
        for livro in self.livros:
            if livro.isbn == isbn:
                self.livros.remove(livro)
                print(f'Livro "{livro.titulo}" removido da biblioteca "{self.nome}".')
                return
        print(f'Livro com ISBN {isbn} não encontrado na biblioteca "{self.nome}".')

    def listar_livros(self):
        if not self.livros:
            print(f'Não há livros na biblioteca "{self.nome}".')
        else:
            print(f'Livros na biblioteca "{self.nome}":')
            for livro in self.livros:
                print(f'Título: {livro.titulo}, Autor: {livro.autor}, ISBN: {livro.isbn}')
    
    def buscar_livro_titulo(self, titulo):
        for livro in self.livros:
            if livro.titulo.casefold() == titulo.casefold():
                print(f'Título: {livro.titulo}, Autor: {livro.autor}, ISBN: {livro.isbn}')
                return livro
        print(f'Livro com título "{titulo}" não encontrado.')
        return None

#Testando as classes

#Criando alguns Livros
livro1 = Livro('O Senhor dos Anéis', 'J.R.R. Tolkien', '978-0261102385')
livro2 = Livro('1984', 'George Orwell', '978-0451524935')
livro3 = Livro('O apanhador no Campo de Centeio', 'J.D. Salinger', '978-0316769488')

#Criando uma Biblioteca
biblioteca =  Biblioteca('Biblioteca Central')

#Adicionando livros à Biblioteca
biblioteca.adicionar_livro(livro1)
biblioteca.adicionar_livro(livro2)
biblioteca.adicionar_livro(livro3)

#Listando livros na Biblioteca
biblioteca.listar_livros()

#Removendo um livro da Biblioteca
biblioteca.remover_livro('978-0451524935')

#Listando livros na Biblioteca após a remoção
biblioteca.listar_livros()

#Removendo um livro que não existe na Biblioteca
biblioteca.remover_livro('978-0000000000')

#Buscando um livro pelo título
biblioteca.buscar_livro_titulo('O Senhor dos Anéis')


