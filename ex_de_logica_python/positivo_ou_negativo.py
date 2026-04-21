numeros = []

num = int(input("Digite um numero inteiro: "))

i = 1

while i <= num:

    outro_num = float(input("digite um numero real positivo ou negativo: "))
    numeros.append(outro_num)

    i = i+1

    if outro_num < 0.0:
        print(f" seu numero é negativo: {outro_num}")
    else:
        print(f"seu numero é positivo: {outro_num}")

print(numeros)