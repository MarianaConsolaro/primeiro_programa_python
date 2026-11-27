import pandas as pd

# 1. Carregar o arquivo CSV
dados = pd.read_csv("dados_santana_AP.csv")

# 2. Selecionar as variáveis dos sensores
variaveis = [
    "MED-PressaoAtm[hPa]",
    "VAL-TempExt[oC]",
    "VAL-UmidExt[%UR]",
    "VAL-TempInt[oC]",
    "VAL-UmidInt[%UR]",
    "Dir-Vento[grau]",
    "Vel-Vento[m/s]",
    "Precipitação[mm/h]"
]

# 3. Calcular as estatísticas
for coluna in variaveis:

    print("\n--------------------------------")
    print("VARIÁVEL:", coluna)
    print("--------------------------------")

    minimo = dados[coluna].min()
    maximo = dados[coluna].max()
    media = dados[coluna].mean()
    mediana = dados[coluna].median()
    moda = dados[coluna].mode().tolist()
    desvio = dados[coluna].std()

    print("Valor mínimo:", round(minimo, 2))
    print("Valor máximo:", round(maximo, 2))
    print("Média:", round(media, 2))
    print("Mediana:", round(mediana, 2))
    print("Moda:", moda)
    print("Desvio padrão:", round(desvio, 2))

# 4. Identificar possíveis outliers pelo método IQR
print("\n========== ANÁLISE DE OUTLIERS ==========")

for coluna in variaveis:

    q1 = dados[coluna].quantile(0.25)
    q3 = dados[coluna].quantile(0.75)

    iqr = q3 - q1

    limite_inferior = q1 - 1.5 * iqr
    limite_superior = q3 + 1.5 * iqr
