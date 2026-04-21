n = int(input("Digite um numero inteiro: "))

if n > 0 :
    num = n % 2
    num2 = n % 5
    num3 = n % 3
    num4 = n % 7

if n == 5 or n == 3 or n == 7 or n == 2:
    print(f"{n} È um numero primo")

elif num == 0 or num2 == 0 or num3 == 0 or num4 == 0:
    print(f"{n} é par" )

else:
    print(f"{n} È um numero primo")   