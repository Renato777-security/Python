'''
O que é Abstração?

e esconder os detalhes internos de implementação e mostrar apenas o que é necessario

a ideia e trabalhar no nivel mais generico e deixar que as classe 
mais especificas implementem os detalhes

'''

from abc import ABC, abstractmethod

# Classe abstrata (não pode ser instanciada diretamente )
class Pessoa(ABC):
    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def apresentar(self): # método abstardo (obrigatorio para as filhas)
        pass

# Classe concreta Cliente
class Cliente(Pessoa):
    def apresentar(self):
        print(f"sou cliente {self.nome}, comprando no sistema ")

# Classe concreta Aluno
class Aluno(Pessoa):
    def apresentar(self):
        print(f"sou aluno {self.nome}, estudando no sistema ")

# p = Pessoa("Carlos")  # isso dá erro: pessoa é abstrata!

c = Cliente("Maria")
a = Aluno("João")

c.apresentar()
a.apresentar()