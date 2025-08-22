febre=input(("Você está com febre? (S/N)"))

if febre == "S":
    dor_de_cabeca = input(("Você está com dor de cabeça (S/N)"))
    if dor_de_cabeca =="S":
        print("Posivel diagnostico: Gripe!")
    else:
        print("Possivel diagnostico: infecção leve.")
else:
    coriza=input(("Você está com coriza? (S/N)"))
    if coriza == "S":
        print("Possivel resfriado comum.")
    else:
        print("Possivel diagnostico: estado normal ou outra condição")