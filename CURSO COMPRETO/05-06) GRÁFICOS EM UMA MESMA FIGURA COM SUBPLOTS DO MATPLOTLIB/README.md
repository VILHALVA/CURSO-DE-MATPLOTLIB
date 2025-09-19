# GRÁFICOS EM UMA MESMA FIGURA COM SUBPLOTS DO MATPLOTLIB
## CONCEITO:
O Matplotlib permite organizar **vários gráficos na mesma figura** utilizando **subplots**. Cada subplot é um gráfico independente, mas todos compartilham a mesma figura.

Existem duas formas principais:

### FORMA 1: `PLT.SUBPLOT(NROWS, NCOLS, INDEX)`:
* Divide a figura em `nrows` linhas e `ncols` colunas.
* `index` indica a posição do gráfico (começa em 1, da esquerda para a direita, de cima para baixo).

### FORMA 2: `FIG, AXES = PLT.SUBPLOTS(NROWS, NCOLS)`:
* Retorna uma **figura (`fig`)** e uma **matriz de eixos (`axes`)**.
* Permite manipular cada gráfico individualmente usando `axes[row, col]`.

## EXEMPLO PRÁTICO: VENDAS MENSAIS:
```python
import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
         "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
vendas = np.random.randint(50, 200, size=12)

# ---------- Criando múltiplos subplots ----------
fig, axes = plt.subplots(2, 2, figsize=(14,10))  # 2 linhas x 2 colunas

# ---------- Gráfico 1: Linha ----------
axes[0,0].plot(meses, vendas, marker='o', color='blue', linestyle='-')
axes[0,0].set_title("Gráfico de Linha")
axes[0,0].set_xlabel("Mês")
axes[0,0].set_ylabel("Vendas (mil R$)")
axes[0,0].grid(True)

# ---------- Gráfico 2: Barra ----------
axes[0,1].bar(meses, vendas, color='green')
axes[0,1].set_title("Gráfico de Barra")
axes[0,1].set_xlabel("Mês")
axes[0,1].set_ylabel("Vendas (mil R$)")
axes[0,1].grid(axis='y')

# ---------- Gráfico 3: Pizza ----------
axes[1,0].pie(vendas, labels=meses, autopct="%1.1f%%", startangle=90)
axes[1,0].set_title("Distribuição Percentual")

# ---------- Gráfico 4: Scatter ----------
axes[1,1].scatter(meses, vendas, color='red', s=100)
axes[1,1].set_title("Gráfico de Dispersão")
axes[1,1].set_xlabel("Mês")
axes[1,1].set_ylabel("Vendas (mil R$)")
axes[1,1].grid(True)

# ---------- Ajustando layout ----------
plt.tight_layout()
plt.show()
```

## EXPLICAÇÕES IMPORTANTES:
* `fig, axes = plt.subplots(2, 2)` cria uma **grade de 2x2 gráficos**.
* Cada gráfico é acessado por `axes[linha, coluna]`.
* `plt.tight_layout()` ajusta automaticamente os espaços entre os gráficos.
* Você pode criar grades maiores, como `3x3`, ou apenas uma linha de gráficos (`1x3`).


