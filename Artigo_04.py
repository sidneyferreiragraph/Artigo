def formar_filas(cores):

    print("\n" + "=" * 60)
    print("PASSO 1: Forma as filas de cores.")
    print("=" * 60)
    
    resultado = []
    contador_filas = 0

    for cor1 in cores:
        for cor2 in cores:
            if cor2 != cor1:
                for cor3 in cores:
                    if cor3 != cor2 and cor3 != cor1:
                        contador_filas += 1
                        fila_formada = [cor1,cor2,cor3]
                        resultado.append(fila_formada)
                        print(f"Fila {contador_filas:3d}: {fila_formada}")

    print(f"\nTotal de filas diferentes: {contador_filas}")
    return resultado    
 
def ordenar_e_imprimir_filas(filas):
    
    print("\n" + "=" * 60)
    print("PASSO 2: Ordena cada fila individualmente")
    print("=" * 60)
    
    filas_ordenadas = []
    ordenadas = []
    
    print("\nTodas as filas ORDENADAS:")
    print("-" * 60)
       
    for idx, fila in enumerate(filas, 1):
        fila_ordenada = sorted(fila)
        filas_ordenadas.append(fila_ordenada)
        print(f"Fila {idx}: {fila_ordenada}")
        
    return filas_ordenadas
    
def remover_duplicatas_sort(lista):
    
    print("\n" + "=" * 60)
    print("PASSO 3: Coloca as filas iguais em uma mesma caixa")
    print("=" * 60)
    
    lista_ordenada = sorted(lista) 
    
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
    print("Quantidade de filas com 3 cores : ", len(lista_ordenada))
    print()
    print("Depois que as filas são ordenadas, temos: ", len(grupo_atual) , " filas em cada caixa.")
    print()
        
    resultado = [lista_ordenada[0]]
    
    for i in range(1, len(lista_ordenada)):
        if lista_ordenada[i] != lista_ordenada[i-1]:
            resultado.append(lista_ordenada[i])
    return resultado

    
cores = ['preto','rosa','amarelo','verde','marrom']

filas_obtidas = formar_filas(cores)
ordenadas = ordenar_e_imprimir_filas(filas_obtidas)
grupos = remover_duplicatas_sort(ordenadas)

print("Todos os grupos com 3 cores:")
for i, grupo in enumerate(grupos, 1):
    print(f"{i:3}. {grupo}")
print(f"Quantidade de grupos com 3 cores: {len(grupos)}")
