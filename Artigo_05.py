def formar_filas(cores):
    resultado = []
    
    for cor1 in cores:
        for cor2 in cores:
            if cor2 != cor1:
                for cor3 in cores:
                    if cor3 != cor2 and cor3 != cor1:
                        fila_formada = [cor1,cor2,cor3]
                        resultado.append(fila_formada)
    return resultado    
 
def ordenar_e_imprimir_filas(filas):
    filas_ordenadas = []
    for idx, fila in enumerate(filas, 1):
        fila_ordenada = sorted(fila)
        filas_ordenadas.append(fila_ordenada)
    return filas_ordenadas
    
def remover_duplicatas_sort(lista):
        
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
    
    resultado = [lista_ordenada[0]]
    
    for i in range(1, len(lista_ordenada)):
        if lista_ordenada[i] != lista_ordenada[i-1]:
            resultado.append(lista_ordenada[i])
    return resultado


cores = ['preto','rosa','amarelo','verde','marrom']

filas_obtidas = formar_filas(cores)
ordenadas = ordenar_e_imprimir_filas(filas_obtidas)
grupos = remover_duplicatas_sort(ordenadas)

print("=== 1. GRUPOS COM 3 CORES DE 5 CORES DADAS ===")

for i, grupo in enumerate(grupos, 1):
    print(f"Grupo {i}: {grupo}")

print(f"\nTotal de grupos: {len(grupos)}")
print("-" * 60)

bandeiras = []

for grupo in grupos:
    for fila in filas_obtidas:
        if sorted(fila) == grupo:
            bandeiras.append(fila)

print("\n=== 2. LISTA COM TODAS AS BANDEIRAS COLORIDAS ===")
print(bandeiras)

print(f"\nTotal de bandeiras: {len(bandeiras)}")
