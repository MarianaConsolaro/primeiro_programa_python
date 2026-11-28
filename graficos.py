
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Criando a base de dados
dados = pd.DataFrame({
    'data_da_coleta': ['01/01/2026', '02/01/2026', '03/01/2026'],
    'temperatura_c': [25.5, 27.0, 24.8],
    'umidade': [70, 65, 80],
    'producao_kg': [150.5, 180.0, 160.2]
})

dados['data_da_coleta'] = pd.to_datetime(
    dados['data_da_coleta'],
    dayfirst=True
)

# GRÁFICO 1 - Histograma de temperatura
plt.figure(figsize=(8, 5))
plt.hist(dados['temperatura_c'], bins=5, edgecolor='black')
plt.title('Distribuição da Temperatura')
plt.xlabel('Temperatura (°C)')
plt.ylabel('Frequência')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('grafico_1_temperatura.png', dpi=300)
plt.show()

# GRÁFICO 2 - Dispersão entre temperatura e produção
plt.figure(figsize=(8, 5))
plt.scatter(
    dados['temperatura_c'],
    dados['producao_kg'],
    s=100
)
plt.title('Relação entre Temperatura e Produção')
plt.xlabel('Temperatura (°C)')
plt.ylabel('Produção (kg)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('grafico_2_dispersao.png', dpi=300)
plt.show()

# GRÁFICO 3 - Produção ao longo dos dias
plt.figure(figsize=(8, 5))
plt.plot(
    dados['data_da_coleta'],
    dados['producao_kg'],
    marker='o',
    linewidth=2
)
plt.title('Variação da Produção por Data')
plt.xlabel('Data da coleta')
plt.ylabel('Produção (kg)')
plt.grid(alpha=0.3)
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('grafico_3_producao.png', dpi=300)
plt.show()

print("Gráficos gerados e salvos com sucesso!")
