'''
O que é polimorfismo?

E quando um mesmo método tem comportamentos diferentes dependendo da classe que usa.

pensa assim:

todas as classes têm o método apresentar()

mas cada classe fala de um jeito proprio quando você chama esse método.
'''


class Pessoa:
    def __init__(self, nome):
        self.nome = nome

    def apresentar(self):
        print(f"Ola, eu sou {self.nome}")

class Cliente(Pessoa):
    def apresentar(self): # mesmo nome, mas comportamento diferente
        print(f"sou aluno {self.nome}, vim comprar algo")

class Aluno(Pessoa):
    def apresentar(self): # memso nome, mas comportamento diferente
        print(f"sou aluno {self.nome} estou estudando")

# Criando objetos
p = Pessoa("Carlos")
c = Cliente("Maria")
a = Aluno("João")

#chamando o MESMO método "apresnetar"
p.apresentar()
c.apresentar()
a.apresentar()
