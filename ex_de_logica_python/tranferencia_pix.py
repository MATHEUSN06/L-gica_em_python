
chave_pix = [
    {'pix':11987816535,'banco':'nunbank','numero da conta':'0451',},
    {'pix':11976125455,'banco':'itau','numero da conta':'0543'},
    {'pix':11986113451,'banco':'inter','numero da conta':'0765'}
]
print("--------------------------------")
print("#1 cadastrar chave pix")
print("#2 buscar chave pix")
print("--------------------------------")

esco1 = int (input("Oque vc deseja 1/2: "))

def cadastro_pix():
    inf_pix = {}
    inf_pix ['chave'] = input ("Digite a chave pix: ")
    inf_pix ['Nome'] = input("digite um nome: ")
    inf_pix ['Banco'] = input("digite o banco: ")
    inf_pix ['Numero da conta'] = input ("Digite o Numero da conta: ")
    
    chave_pix.append(inf_pix)

def busca_pix():
    busca = int(input("digite a chave pix que deseja buscar: "))
    encontrado = False

    for x in chave_pix:
         
            if x['pix'] == busca:
                print(f"essa chave pix é valida{x}")
                encontrado = True

    if not encontrado :
        print("essa chave não e valida!!")
                
    
if esco1 == 1:
    cadastro_pix()
    esco = 'S'

    while esco == 'S':  
        esco = input("deseja cadastrar chave pix s/n: ").upper()

    print("Chaves cadastradas")
    for x in chave_pix:
        print("-------------------------------------------------------------")
        print(x)
        print("-------------------------------------------------------------")

elif esco1 == 2:
    busca_pix()
    esco = 'S'

    while esco == 'S':
        esco = input("deseja fazer mais uma busca s/n: ").upper()

    print("\n----------------------Chaves cadastradas-------------------------")
    for x in chave_pix:
        
        print("-----------------------------------------------------------------")
        print(x)
        print("-----------------------------------------------------------------")
else:
    print("Opção invalida!!")
