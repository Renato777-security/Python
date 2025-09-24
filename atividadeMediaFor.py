soma_das_notas = 0
for i in range (5):
    nota=int(input(f"digite a {i+1}ª nota: "))
    soma_das_notas += nota

media = soma_das_notas /5
print(f"a media {media} deu: ")