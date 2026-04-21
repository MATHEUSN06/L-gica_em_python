lista =[]

resposta = "SIM"

while resposta =="SIM":
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    altura = float(input("Digite sua altura: "))

  
    resposta = input("Quer continuar adicionando pessoas na lista \"SIM\": ").upper()
    lista.append([nome,idade,altura])

print("----------------------------------------lista-------------------------------------------------")
for x in lista:
    print("----------------------------------------------------------------------------------------------")
    print("Nome: ",x[0])
    print("----------------------------------------------------------------------------------------------")
    print("Idade: ",x[1])
    print("----------------------------------------------------------------------------------------------")
    print("Altura: ",x[2])
    print("----------------------------------------------------------------------------------------------")

escolha1 = input("\n Você quer pesquisar alguma pessoa na lista \"SIM\": ").upper()


if escolha1 =="SIM":
    qual = input("Digite qual pessoal deseja pesquisar: ")
    def pesquisar_na_lista(lista,qual):
        for x in lista:
            if x[0] == qual:
                print("----------------------------------------------------------------------------------------------")
                print("Idade da pessoa pesquisada: ",x[1])
                print("----------------------------------------------------------------------------------------------")
                print("Altura da pessoa pesquisada: ",x[2])
                print("----------------------------------------------------------------------------------------------")

    pesquisar_na_lista(lista,qual)            


else:
    print("Muito bem...")
    print("----------------------------------------------------------------------------------------------")


escolha2 = input("\n Você quer remover alguma pessoa da lista \"SIM\": ").upper()

if escolha2 == "SIM": 
    qual = input("Digite qual pessoal deseja remover: ")

    def remover_pessoa(lista,qual):
        for x in lista:
            if x[0] == qual:
                lista.remove(x)
                print("------------------------------Aqui está a nova lista-----------------------------------------")
                print(lista)
    remover_pessoa(lista,qual)
else: 
     print("Muito bem...")
     print("----------------------------------------------------------------------------------------------")  

escolha3 = input("\n Você quer adionar alguma pessoa da lista \"SIM\": ").upper()

if escolha3 =="SIM":
    nome = input("Digite qual pessoa quer adionar na lista: ")
    idade = int(input("Digite a idade da pessoa nova: "))
    altura = float(input("Digite a altura da pessoa nova: "))
    lista.append([nome,idade,altura])
    print("------------------------------Aqui está a lista atualizada-----------------------------------------")
    for x in lista:
        print("----------------------------------------------------------------------------------------------")
        print("Nome: ",x[0])
        print("----------------------------------------------------------------------------------------------")
        print("Idade: ",x[1])
        print("----------------------------------------------------------------------------------------------")
        print("Altura: ",x[2])
        print("----------------------------------------------------------------------------------------------")
       
else: 
    print("----------------------------------------------------------------------------------------------")      
    print("Muito bem..., chegamos ao fim :/")
    print("----------------------------------------------------------------------------------------------")   