
import pandas as panda
import json


colunas = []

camposEsperados = [
    "NO_ENTIDADE", "CO_ENTIDADE", "NO_UF", "SG_UF", "CO_UF",
    "NO_MUNICIPIO", "CO_MUNICIPIO",
    "NO_REGIAO_GEOG_INTERM", "CO_REGIAO_GEOG_INTERM",
    "NO_REGIAO_GEOG_IMED", "CO_REGIAO_GEOG_IMED",
    "NU_ANO_CENSO", "NO_REGIAO", "CO_REGIAO",
    "QT_MAT_BAS", "QT_MAT_INF", "QT_MAT_FUND",
    "QT_MAT_MED", "QT_MAT_PROF", "QT_MAT_EJA", "QT_MAT_ESP"
] #21



colunasEmComum = [
    "NU_ANO_CENSO", "NO_REGIAO", "CO_REGIAO",
    "NO_UF", "SG_UF", "CO_UF",
    "NO_MUNICIPIO", "CO_MUNICIPIO",
    "NO_REGIAO_GEOG_INTERM", "CO_REGIAO_GEOG_INTERM",
    "NO_REGIAO_GEOG_IMED", "CO_REGIAO_GEOG_IMED",
    "NO_ENTIDADE", "CO_ENTIDADE"
]


tabela1 = panda.read_csv(
    './Tabela_Escola_2025_V2.csv',
    encoding="latin-1",
    sep=";",
    usecols=colunasEmComum
)

tabela2 = panda.read_csv(
    './Tabela_Matricula_2025_V2.csv',
    encoding="latin-1",
    sep=";",
    usecols=colunasEmComum + [
        "QT_MAT_BAS", "QT_MAT_INF", "QT_MAT_FUND",
        "QT_MAT_MED", "QT_MAT_PROF", "QT_MAT_EJA", "QT_MAT_ESP"
    ]
)


tabela1 = tabela1.query('CO_UF == 25')
tabela2 = tabela2.query('CO_UF == 25')


# print()
# print(f"faltano: {(tabela2.head)}")
# print()
# print(f"faltano colunas: {(tabela2.columns)}")



tabelaFinal = panda.merge(tabela1, tabela2, on=colunasEmComum, how="left")

tabelaFinal = tabelaFinal[camposEsperados].copy()



colunasMatricula = [
    "QT_MAT_BAS", "QT_MAT_INF", "QT_MAT_FUND",
    "QT_MAT_MED", "QT_MAT_PROF", "QT_MAT_EJA", "QT_MAT_ESP"
]

tabelaFinal[colunasMatricula] = tabelaFinal[colunasMatricula].fillna(0)



listaFinalDeObjetos = tabelaFinal.to_dict(orient="records")




def transformers(item):

    if hasattr(item, "item"):
        return item.item() #converte o tipo numpy pra um nativo (boolean)



print(f"Colunas: {len(camposEsperados)}")
print(f"Campos esperados: {len(camposEsperados)}")

print()

print(f"Colunas: {camposEsperados}")

print()

# print(listaFinalDeObjetos)



with open("./data.json", "w", encoding="utf-8") as exemplo:
    json.dump(listaFinalDeObjetos,exemplo, ensure_ascii=False, indent=4, default=transformers)


print()
print(f"Quantidade de instituições: {len(listaFinalDeObjetos)}")
print("Arquivo json criado")
