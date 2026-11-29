from datetime import date


class Pessoa:
    """Representa uma pessoa e demonstra métodos de classe e estáticos."""

    def __init__ (self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    #um metodo de classe para criar 
    #um objeto pessoa a partir do ano de nascimento

    @classmethod
    def a_partir_ano_nascimento(cls, nome, ano):
        if ano > date.today().year:
            raise ValueError("O ano de nascimento não pode estar no futuro.")
        return cls(nome, date.today().year - ano)
    
    #metodo estático para verificar se é maior de idade
    @staticmethod
    def eh_maior(idade):
        return idade >= 18

pessoa1 = Pessoa('Ventury', 62)
print (pessoa1.nome)
print (pessoa1.idade)
print(pessoa1.eh_maior(pessoa1.idade))

pessoa2 = Pessoa.a_partir_ano_nascimento('LUG', 2006)
print ('\n' + pessoa2.nome)
print (pessoa2.idade)
print(pessoa2.eh_maior(pessoa2.idade))

pessoa3 = Pessoa.a_partir_ano_nascimento('Anderson', 2023)
print ('\n' + pessoa3.nome)
print (pessoa3.idade)
print(pessoa3.eh_maior(pessoa3.idade))

