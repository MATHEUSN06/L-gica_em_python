lista_series = []

print('-'*50)
print(f"{' '* 10}Bem vindo ao Gerenciador de Séries{' '* 10}")
print('-'*50)


def cadastrar_serie():
    serie = {}

    print('-'*50)
    serie ['nome'] = str(input("Digite o nome da serie: \n"))
    print('-'*50)
    serie ['episodios'] = int(input("digite quantos episódios a série tem no total: \n"))
    print('-'*50)
    serie ['temporadas'] = int(input("digite agora quantas temporadas tem essa série: \n"))
    print('-'*50)
    serie ['assistidos'] = int(input("Digite quantos episódios já foram assistidos: \n"))
    print('-'*50)

    lista_series.append(serie)

    print(f"A série {serie['nome']} foi cadastrada com sucesso!! ")
    print('-'*50)


def exibir_lista():
    contador = 0
    porcetagem = 0.0
    episodios_assistidos = 0
    

    print("Resumo das séries assistidas:\n")
    for j in lista_series:
        assistidos = j['assistidos']
        episodios = j['episodios']

        if episodios > 0 or episodios >= assistidos:

            porcetagem = ((assistidos / episodios)*100)
            contador += 1
            episodios_assistidos += assistidos
            
            print(f"{contador}.  {j['nome']}      |       Temporada {j['temporadas']}      |       Episódio {j['assistidos']} de {j['episodios']}      |        Progresso: {porcetagem:.2f}% \n")


        elif episodios < assistidos:
            print("informação invalida!!, O número de episódios assisdidos é maior que o total de episódios")

        else:
            print("ERRO")

    print(f"Total de séries cadastradas: {contador}")
    print(f"Total de episódios assistidos até agora: {episodios_assistidos}") 

while True:
    res = input("Deseja cadastrar uma série? <s/n>: \n").upper()
    print('-'*50)

    if res == 'S':
        cadastrar_serie()

    elif res == 'N':
        exibir_lista()
        
        break   

    else:
        print("Digite uma resposta válida 'S' ou 'N'")


