tempo=int(input("Digite o tempo que levou: "))
velocidade=int(input("Digite a velocidade media em Km/h: "))

distancia=tempo*velocidade

litros=distancia/12

print(f"total de litros: {litros:.3f}")