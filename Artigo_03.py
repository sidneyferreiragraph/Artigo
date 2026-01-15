def filas(cores):
    
    filas = []          
    
    for cor1 in cores:
        for cor2 in cores:
                if cor2 != cor1:
                    for cor3 in cores:
                        if cor3 != cor2 and cor3 != cor1:
                            for cor4 in cores:
                                if cor4 != cor3 and cor4 != cor2 and cor4 != cor1:
                                    for cor5 in cores:
                                        if cor5 != cor4 and cor5 != cor3 and cor5 != cor2 and cor5 != cor1:
                                            fila = cor1,cor2,cor3,cor4,cor5
                                            filas.append(fila) 
    
    return filas

def remover_duplicatas_sort(lista):

    ultimos_ordenados =[]

    for tupla in lista:
        inicio = tupla[:-2]
        dois_final_ordenados = sorted(tupla[-2:])
        nova_tupla = inicio + tuple(dois_final_ordenados)
        ultimos_ordenados.append(nova_tupla)
        
    lista_ordenada = sorted(ultimos_ordenados) 
  
    lista_de_listas = []
    grupo_atual = []
    for i in range(len(lista_ordenada)):
        if i == 0 or lista_ordenada[i] == lista_ordenada[i - 1]:
            grupo_atual.append(lista_ordenada[i])
        else:
            lista_de_listas.append(grupo_atual)
            grupo_atual = [lista_ordenada[i]]
    lista_de_listas.append(grupo_atual)
    
    for i, uplas in enumerate(lista_de_listas, 1):
        print(f"{i:3}. {uplas}")
    print()
    print("Número de filas: ", len(lista_ordenada))
    print()
    print("Número de filas repetidas em cada caixa: ", len(grupo_atual))
    print()
    
    
    resultado = [lista_ordenada[0]]

    for i in range(1, len(lista_ordenada)):
        if lista_ordenada[i] != lista_ordenada[i-1]:
            resultado.append(lista_ordenada[i])
    return resultado


cores = ['preto','rosa','amarelo','verde','marrom']

todas_filas = filas(cores)
bandeiras = remover_duplicatas_sort(todas_filas)


print(f"\nBandeiras: ")
for i, perm in enumerate(bandeiras, 1):
    print(f"{i:3}. {perm[:-2]}")
print(f"Quantidade de bandeiras: {len(bandeiras)}")














