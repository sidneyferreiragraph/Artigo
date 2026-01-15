cores = ['preto','rosa','amarelo','verde','marrom']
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

colunas = 3

print(f"\nFilas:  ")
for i, fila in enumerate(filas):
    print(f"{fila}", end=",")
    if (i + 1) % colunas == 0:
        print()

if len(filas) % colunas != 0:
    print()
    
print('Quantidade de filas: ', len(filas))
