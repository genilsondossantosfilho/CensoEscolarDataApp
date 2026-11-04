import pandas as panda
import json


colunas = []

tabela1 = panda.read_csv('./Tabela_Matricula_2025_V2.csv', encoding="latin-1",  sep=";", nrows=19)

camposEsperados = ["NO_ENTIDADE", "CO_ENTIDADE", "NO_UF", "SG_UF", "CO_UF", "NO_MUNICIPIO", "CO_MUNICIPIO", "NO_MESORREGIAO", "CO_MESORREGIAO", "NO_MICRORREGIAO", "CO_MICRORREGIAO", "NU_ANO_CENSO", "NO_REGIAO", "CO_REGIAO", "QT_MAT_BAS", "QT_MAT_INF", "QT_MAT_FUND", "QT_MAT_MED", "QT_MAT_PROF", "QT_MAT_EJA", "QT_MAT_ESP"] #21

todas = tabela1.columns

for i in todas:
    if (i in camposEsperados):
        colunas.append(i)
    

tabela1 = panda.read_csv('./Tabela_Matricula_2025_V2.csv', encoding="latin-1",  sep=";", nrows=18, usecols=colunas)


listaFinalDeObjetos = []

numeroDeLinhas = tabela1.shape[0]



tabela2 = panda.read_csv('./Tabela_Escola_2025_V2.csv', encoding="latin-1",  sep=";", nrows=21)

# print()
# print(f"faltano: {(tabela2.head)}")
# print()
# print(f"faltano colunas: {(tabela2.columns)}")

if ('NO_MESORREGIAO' in tabela2):
    print(True)
else:
    print(False)

# todas2 = tabela2.columns

# colunas2 = []


# for i in todas2:
#     if (i in camposEsperados):
#         colunas2.append(i)


# for a in tabela1:
#     item = {a}
#     listaFinalDeObjetos.append(item)


# print(listaFinalDeObjetos)

# print(tabela1.loc[0,'NO_REGIAO'])

# contador = -1

for linha in range(len(colunas)):
    # contador +=1
    # listaFinalDeObjetos.append({colunas[contador]:tabela1.loc[contador,colunas[contador]]})
    item = {}

    for coluna in colunas:
        item[coluna] = tabela1.loc[linha,coluna]

    listaFinalDeObjetos.append(item)


print(f"Colunas: {len(colunas)}")
# print(f"Colunas2: {len(colunas2)}")
print(f"Campos esperados: {len(camposEsperados)}")

print()
print(f"Colunas: {colunas}")
print()
# print(f"Colunas2: {(colunas2)}")
print()
print(f"CamposEsperados: {(camposEsperados)}")

#NO_MESORREGIAO', 'CO_MESORREGIAO', 'NO_MICRORREGIAO', 'CO_MICRORREGIAO ta faltando

# print(colunas[0])

# print(listaFinalDeObjetos)
# print(tabela1.loc[0,colunas[0]])


# listaFinalDeObjetos = tabela1.to_dict(orient="records")
# print(len(listaFinalDeObjetos))

def transformers(item):
    if hasattr(item, "item"): ##has atribute (este obj tem o metodo q so os itens do tipo numpy teriam?)
        return item.item() #converte o tipo numpy pra um nativo (boolean)



with open("./data.json","w", encoding="utf-8") as exemplo:
    json.dump(listaFinalDeObjetos, exemplo, ensure_ascii=False, indent=4, default=transformers)

