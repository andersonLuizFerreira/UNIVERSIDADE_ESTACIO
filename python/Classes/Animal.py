from abc import ABC, abstractmethod


class Animal(ABC):
    """Classe-base: subclasses precisam definir som e movimento."""
    def __init__(self, nome):
        self.nome = nome
    
    @abstractmethod
    def falar(self):
        raise NotImplementedError

    @abstractmethod
    def mover(self):
        raise NotImplementedError

#Subclasse Cachorro que sobrescreve os métodos falar e mover

class Cachorro(Animal):
    def falar(self):
        return "Au!"
    def mover(self):
        return f"{self.nome} está andando"

#Subclasse Gato que sobrescreve os métodos falar e mover
class Gato(Animal):
    def falar(self):
        return "Miau!"
    def mover(self):
        return f"{self.nome} está andando"

#Subclasse vaca que sobrescreve os métodos falar e mover
class Vaca(Animal):
    def falar(self):
        return "Muu!"
    def mover(self):
        return f"{self.nome} está andando"

class Voador:
    def voar(self):
        return f"{self.nome} está voando"

#Mixin para animais que podem nadar
class Nadador:
    def nadar(self):
        return f"{self.nome} está nadando"

#Subclasse Pato que herda de Animal, Voador e Nadador
class Pato(Animal, Voador, Nadador):
    def falar(self):
        return "Quack!"
    def mover(self):
        return f"{self.andar()}, {self.nadar()} E {self.voar()}"
    
    def andar(self):
        return f"{self.nome} está andando"
    
class Jacare(Animal, Nadador):
    def falar(self):
        return 'Arrrg!'
    
    def andar(self):
        return f'{self.nome} está andando'
    
    def mover(self):
        return f"{self.andar()}, E {self.nadar()}"
    
#Função que usa polimorfismo para chamar o método falar
def fazer_som(animal):
    return animal.falar()

#Função que usa polimorfismo para chamar o método mover
def fazer_movimento(animal):
    return animal.mover()

#Instancias das classes
cachorro = Cachorro("Lug")
gato = Gato('Floquinho')
vaca = Vaca('Mimosa')
pato = Pato('Pato Donald')
jacare = Jacare('Croc')

# Chamando os métodos poliformicos
print (fazer_som(cachorro))
print (fazer_som(gato))
print (fazer_som(vaca))
print (fazer_som(pato))
print (fazer_som(jacare))

#Chamando os movimentos
print(fazer_movimento(cachorro))
print(fazer_movimento(gato))
print(fazer_movimento(vaca))
print(fazer_movimento(pato))
print(fazer_movimento(jacare))

