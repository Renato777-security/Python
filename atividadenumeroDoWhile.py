while True:
    
        numero = int(input("Digite um número entre 0 e 10: "))
        
        if 0 <= numero <= 10:
            print(f"O número digitado é válido: {numero}")
            break  
        else:
            print("Número fora do intervalo permitido. Tente novamente.")
    
        print("Entrada inválida. Por favor, digite um número inteiro.")

