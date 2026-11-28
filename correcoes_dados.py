
# Remover registros duplicados
dados = dados.drop_duplicates()

# Preencher valores ausentes com a média
colunas_numericas = [
    'temperatura_°c',
    'umidade_%',
    'producao_kg'
]

for coluna in colunas_numericas:
    dados[coluna] = dados[coluna].fillna(
        dados[coluna].mean()
    )

# Verificar se ainda existem inconsistências
print("Registros duplicados:", dados.duplicated().sum())
print("\nValores ausentes:")
print(dados.isnull().sum())
