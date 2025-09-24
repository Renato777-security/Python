num1=int(input("Digite o primeiro numero: "))
operação=input("Digite a operação numerica (+,-,*,/): ")
num2=int(input("Digite a segundo numero: "))

if operação == "+":
    print(num1+num2)

elif operação == "-":
    print(num1-num2)

elif operação == "*":
    print(num1*num2)

elif operação == "/":
    print(num1/num2)

else:
    print("Por favor digite uma operação matematica")