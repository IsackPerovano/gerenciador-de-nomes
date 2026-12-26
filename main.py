from datetime import datetime

lista = []

def escolha():

    while True:
        print("\n 1 - Adicionar \n 2 - Listar \n 3 - Remover \n 4 - Ordenar \n 5 - Sair") 
        value = int(input("Digite a opcao (apenas o numero): "))

        match value:
            case 1:
                adicionar(lista)
            case 2: 
                listar(lista)
            case 3: 
                remover(lista)
            case 4:
                ordenar(lista)
            case 5:
                break

def adicionar(lista): ## {
    
    try:    
        nome = input("\n Digite o nome: ").strip()
        nasc = datetime.strptime(input("Digite a data de nascimento (DD/MM/AAAA): ").strip(), "%d/%m/%Y").date()
    
        lista.append({
            "nome" : nome,
            "nasc" : nasc
        })
    
        return

    except ValueError :
        print("Valores vazios")

## }


def listar(lista):
        if(not lista):
            print("\n Lista vazia, favor preenche-la com dados primeiramente")

        try:

            for chave, valor in enumerate(lista):
                print(f"{chave} - {valor}")

            return 

        except ValueError :
                print("Valores vazios")


def remover(lista):
        if(not lista):
            print("\n Lista vazia, favor preenche-la com dados primeiramente")
            return
        
        try:

            for chave, valor in enumerate(lista):
                print(f"{chave} - {valor}")
            
            rem = int(input("\n Digite o valor ao lado de qual elemento deseja remover: "))

            if 0 <= rem and rem < len(lista):
                lista.pop(rem)
                print("Remoção feita com sucesso")
                return
            
            else:
                print("Indice invalido")
            

        except ValueError :
                print("Valores vazios")


def ordenar(lista): ## {

    while True:
        print("\n 1 - A-Z \n 2 - Z-A \n 3 - Ascendente \n 4 - Descendente \n 5 - Sair") 
        value = int(input("Digite a opcao (apenas o numero): "))

        def az(lista):
            lista.sort(key=lambda pessoa: pessoa["nome"])
            return print(lista)

        def za(lista):
            lista.sort(key=lambda pessoa: pessoa["nome"], reverse = True)
            return print(lista)
    
        def asc(lista):
            lista.sort(key=lambda pessoa: pessoa["nasc"])
            return print(lista)
        
        def desc(lista):
            lista.sort(key=lambda pessoa: pessoa["nasc"], reverse = True)
            return print(lista)
            
        match value:
            case 1:
                az(lista)
            case 2:
                za(lista)
            case 3:
                asc(lista)
            case 4:
                desc(lista)
            case 5:
                break
        
    return

## }

escolha()