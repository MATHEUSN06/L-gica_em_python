lista_despesas = []

def add_despesa():

    while True:

        despesa = {}
        print("escolha o tipo de despesa correspondente")
        print("*" * 50)
        print("#1 Alimentação")
        print("#2 Transporte")
        print("#3 Moradia")
        print("#4 Lazer")
        print("#5 Outros")

        print("*" * 50)
        
        despesa ['nome'] = int (input('Digite o tipo da dispesa: '))
        print("*" * 50)

        despesa  ['valor'] = float(input("digite qual vai ser o valor da despesa: "))
        print("*" * 50)

        lista_despesas.append(despesa)

        if despesa["nome"] == 1:
            print("Despesa de alimentação foi adicionada na lista!!")
            print("*" * 50)
            break

        elif despesa ["nome"] == 2:
            print("Despesa de Transporte foi adicionada na lista!!")
            print("*" * 50)
            break


        elif despesa ["nome"] == 3:
            print("Despesa de Moradia foi adicionada na lista!!")
            print("*" * 50)
            break
   

        elif despesa ["nome"] == 4:
            print("Despesa de Lazer foi adicionada na lista!!")
            print("*" * 50)
            break
   

        elif despesa ["nome"] == 5:
            print("Despesa de Outros foi adicionada na lista!!")
            print("*" * 50)
            break


        elif despesa ['nome'] > 5 or despesa ['nome'] < 1:
            print(" Digite um número valido!") 
            break
          
        else:
            print(" digite uma Numero entre 1 a 5")
           
           
def cal_desp():
    
    novo_valor = 0.0

    for x  in lista_despesas:
    
        valor = x['valor']   

        if valor >= 0:
            novo_valor += valor
        else:
            print("Digite um valor maior que 0")
            
                
    print(f"Total de despesas: R$ {novo_valor}\n")

    nome = x['nome']
    

    novo_v1 = 0.0 ##  alimentação
    novo_v2 = 0.0 ##  Transporte
    novo_v3 = 0.0 ##  Moradia
    novo_v4 = 0.0 ##  Lazer
    novo_v5 = 0.0 ##  Outros

    for x in lista_despesas:
        valor2 = x['valor']

        if x['nome'] == 1 and valor2 >= 0.0:
            novo_v1 += valor2

        elif x['nome'] == 2 and valor2 >= 0.0:
            novo_v2 += valor2   

        elif x['nome'] == 3 and valor2 >= 0.0:
            novo_v3 += valor2

        elif x['nome'] == 4 and valor2 >= 0.0:
            novo_v4 += valor2          

        elif x['nome'] == 5 and valor2 >= 0.0:
            novo_v5 += valor2

        else:
            print("erro")       

    print(f"Alimentação -            R$ {novo_v1} \n")  
    print(f"Transporte  -           R$ {novo_v2} \n") 
    print(f"Moradia -               R$ {novo_v3} \n")
    print(f"Lazer  -                R$ {novo_v4} \n")
    print(f"Outros  -               R$ {novo_v5} \n")


while True:
    resp = str(input("Deseja adicionar uma despesa na lista <s/n>: \n").upper())
    print("*" * 50)

    if resp == "S":
            add_despesa()

    elif  resp == "N":
        cal_desp()
        print("fim")
        break
           
    else:
        print(" Escreva uma resposta válida!! <S/N>")    


        






