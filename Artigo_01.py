cores = ['preto','rosa','amarelo','verde','marrom']
bandeiras = []          

for cor1 in cores:
    for cor2 in cores:
            if cor2 != cor1:
                for cor3 in cores:
                    if cor3 != cor2 and cor3 != cor1:
                        bandeira = cor1,cor2,cor3
                        bandeiras.append(bandeira) 

colunas = 5

print(f"\nBandeiras:  ")
for i, bandeira in enumerate(bandeiras):
    print(f"{bandeira}", end=",")
    if (i + 1) % colunas == 0:
        print()

if len(bandeiras) % colunas != 0:
    print()
    
print('Quantidade de bandeiras: ', len(bandeiras))
