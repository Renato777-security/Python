import random
numero = random.randint(1,5)
tentativas = 0

while True:
    palpite=int(input("digite um numero 1 ate 5: "))
    tentativas +=1
    if palpite <numero:
        print("O numero é maior")
    elif palpite >numero:
        print("O numero é menor")
    else:
        print("Você acertou o numero")
    break