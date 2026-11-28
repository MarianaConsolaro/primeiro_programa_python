
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Criando dados simulados dos sensores
np.random.seed(42)

tempo = np.arange(0, 480)

temperatura = 60 + tempo * 0.025 + np.random.normal(0, 1, 480)
vazao = 100 - tempo * 0.025 + np.random.normal(0, 1.5, 480)
pressao = 5 + np.random.normal(0, 0.15, 480)

# Simulando alterações que indicam possíveis falhas
temperatura[300:] += np.linspace(0, 15, 180)
vazao[300:] -= np.linspace(0, 20, 180)
pressao[300:] += np.linspace(0, 1.5, 180)

# Criando os gráficos
fig, ax = plt.subplots(3, 1, figsize=(10, 12))

ax[0].plot(tempo, temperatura)
ax[0].set_title("Temperatura do Motor")
ax[0].set_ylabel("Temperatura (°C)")
ax[0].set_xlabel("Tempo (min)")
ax[0].axvline(300, linestyle="--", label="Início da anomalia")
ax[0].legend()
ax[0].grid()

ax[1].plot(tempo, vazao)
ax[1].set_title("Vazão do Sistema")
ax[1].set_ylabel("Vazão (L/min)")
ax[1].set_xlabel("Tempo (min)")
ax[1].axvline(300, linestyle="--", label="Início da anomalia")
ax[1].legend()
ax[1].grid()

ax[2].plot(tempo, pressao)
ax[2].set_title("Pressão do Sistema")
ax[2].set_ylabel("Pressão (bar)")
ax[2].set_xlabel("Tempo (min)")
ax[2].axvline(300, linestyle="--", label="Início da anomalia")
ax[2].legend()
ax[2].grid()

plt.tight_layout()  

# Salvando a imagem
plt.savefig("analise_sensores.png", dpi=300)
plt.show()
