
lista_compras = []

loop = 'N'

def adicionar_produto():
    item = {}
    item ['nome'] = input("Digite o nome do iten que deseja adicionar na lista de compras: ")
    item ['valor'] = float (input(" Digite o valor desse iten: "))
 
    lista_compras.append(item) 

loop = input("Deseja adicionar um iten na de compras <s/n>: ").upper()


def contador_d_itens():
    if len(lista_compras) == 0:
        print(" Nenhum iten foi adicionado na lista!")
    else:

        print("-------------------------------------------------------------------------")
        print(f"Você cadastrou {len(lista_compras)} produto(s) no total.")
        print("-------------------------------------------------------------------------")


def produto_maior():
    if len(lista_compras) > 1:

        produto = lista_compras[1]
        
        for x in lista_compras:
            if x['valor'] > produto['valor']:
                print(f"O produto {x['nome']} é o iten de maior valor: {x['valor']}")
                print("-------------------------------------------------------------------------")
    else:
        print("-------------------------------------------------------------------------")
        print("Não existem 2 itens ou mais para serem comparados")
        print("-------------------------------------------------------------------------")

def produto_menor():
    if len(lista_compras) == 0:
        print("Nenhum item na lista!")
        
    elif len(lista_compras) == 1:

        print("Só tem um unico produto, não é possivel fazer comparações")
    
    elif len (lista_compras) > 1:

        produto = lista_compras[1]
        for x in lista_compras:
            if x['valor'] < produto['valor']:
                print(f"O produto {x['nome']} é o iten de menor valor: {x['valor']}")
                print("-------------------------------------------------------------------------")

    else:
        print("-------------------------------------------------------------------------")
        print("Não existem 2 itens ou mais para serem comparados -------------------")         
        print("-------------------------------------------------------------------------")


while loop == 'S':
    adicionar_produto()
    loop = input("Deseja adicionar outro iten <s/n>: ").upper()

if loop == 'N':
    contador_d_itens()
    produto_maior()
    produto_menor()
    
    print("Sua lista de compras completa")
    print(len(lista_compras))
    for x in lista_compras:
        print(x)


