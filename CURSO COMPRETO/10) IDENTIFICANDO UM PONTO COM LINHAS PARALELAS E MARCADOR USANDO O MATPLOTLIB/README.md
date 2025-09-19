# IDENTIFICANDO UM PONTO COM LINHAS PARALELAS E MARCADOR USANDO O MATPLOTLIB
Vamos criar um exemplo de como **identificar um ponto específico em um gráfico** usando **linhas paralelas (horizontais e verticais)** e um **marcador destacado**. Esse recurso é muito útil para **destacar valores importantes**, como máximos, mínimos ou pontos de interesse.

## EXEMPLO:
```python
import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Escolhendo o ponto a destacar (por exemplo, máximo)
idx_max = y.argmax()
x_max = x[idx_max]
y_max = y[idx_max]

# ---------- Criando gráfico ----------
plt.figure(figsize=(10,5))
plt.plot(x, y, label='Seno', color='blue', linewidth=2)

# Marcador no ponto específico
plt.scatter(x_max, y_max, color='red', s=100, zorder=5, label='Máximo')

# Linhas paralelas (horizontal e vertical)
plt.axhline(y=y_max, color='red', linestyle='--', linewidth=1)
plt.axvline(x=x_max, color='red', linestyle='--', linewidth=1)

# Anotação
plt.annotate(f"Máximo: ({x_max:.2f}, {y_max:.2f})",
             xy=(x_max, y_max),
             xytext=(x_max+1, y_max+0.2),
             arrowprops=dict(facecolor='black', arrowstyle='->'),
             fontsize=10)

# Personalização
plt.title("Identificando um Ponto com Linhas Paralelas e Marcador")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.legend()
plt.show()
```

## EXPLICAÇÃO DO CÓDIGO:
1. `plt.scatter()` → adiciona um marcador no ponto destacado.
2. `plt.axhline(y=...)` → desenha uma linha **horizontal** passando pelo valor Y do ponto.
3. `plt.axvline(x=...)` → desenha uma linha **vertical** passando pelo valor X do ponto.
4. `plt.annotate()` → adiciona **texto com seta** indicando o ponto.
5. `zorder=5` → garante que o marcador fique **sobreposto à linha**.
