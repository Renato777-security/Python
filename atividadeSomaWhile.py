soma = 0

print("Digite números inteiros para somar.")
print("Para sair, digite 0.")

while True:
    
        numero = int(input("Digite um número: "))
        if numero == 0:
          
            break
        soma += numero

print(f"A soma total dos números digitados é: {soma}")