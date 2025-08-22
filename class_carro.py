#classe = palavra chave no python para definir uma classe
#Carro = nome que damos a classe. por econvenção começa com letra maiúscula se for nome composto, usamos camel case ex: MinhaCasa


class Carro:
    #def = palavra chave que define uma função ou método no python
    #__init__ = método construtor da classe. Ele é chamado automaticamente quando criamos a classe com um novo objeto. Serve para inicializar atributos do objeto.  
    #self = uma  referência ao proprio objeto que está sendo criado
     def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

     def acelerar(self):
       print(f"O carro {self.marca} {self.modelo} esta acelerando")

# Criando dois objetos diferentes
carro1 = Carro("Toyota", "Corolla")
carro2 = Carro("Honda", "Civic")
carro3 = Carro("Ferrari", "Enzo")

#chamando métodos
carro1.acelerar() # Usa os atributos do carro1
carro2.acelerar() # usa os atributos do carro2
carro3.acelerar() # usa os atributos do carro3