
import pandas as pd
import numpy as np

# Criação de uma base de dados de exemplo
dados = pd.DataFrame({
    'Data da Coleta': ['01/01/2026', '02/01/2026', '03/01/2026'],
    'Temperatura (°C)': ['25,5', '27,0', '24,8'],
    'Umidade (%)': ['70', '65', '80'],
    'Producao (kg)': ['150,5', '180,0', '160,2']
})

# Padronização dos nomes das colunas
dados.columns = (
    dados.columns
    .str.lower()
    .str.strip()
    .str.replace(' ', '_')
    .str.replace(r'[()]', '', regex=True)
)

# Conversão da coluna de data
dados['data_da_coleta'] = pd.to_datetime(
    dados['data_da_coleta'],
    dayfirst=True
)

# Conversão das variáveis numéricas
colunas_numericas = [
    'temperatura_°c',
    'umidade_%',
    'producao_kg'
]

for coluna in colunas_numericas:
    dados[coluna] = (
        dados[coluna]
        .str.replace(',', '.', regex=False)
        .astype(float)
    )

# Verificação da estrutura dos dados
print("Dimensões:", dados.shape)
print("\nTipos das variáveis:")
print(dados.dtypes)
print("\nBase de dados tratada:")
print(dados)
