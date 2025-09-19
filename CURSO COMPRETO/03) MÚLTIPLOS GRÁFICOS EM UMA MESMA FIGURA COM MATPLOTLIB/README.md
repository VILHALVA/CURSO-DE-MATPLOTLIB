# MÚLTIPLOS GRÁFICOS EM UMA MESMA FIGURA COM MATPLOTLIB
## CONCEITO:
O Matplotlib permite colocar **vários gráficos em uma única figura**, facilitando comparações visuais. Isso é feito principalmente com:

```python
fig, axes = plt.subplots(nrows, ncols)
```

* `nrows` → número de linhas de gráficos
* `ncols` → número de colunas de gráficos
* `axes` → objeto ou array de objetos gráficos que você pode personalizar individualmente

## EXEMPLO PRÁTICO: VENDAS MENSAIS (LINHA E BARRA):
```python
import numpy as np
import matplotlib.pyplot as plt

# Dados
meses = np.array(["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
                  "Jul", "Ago", "Set", "Out", "Nov", "Dez"])
vendas = np.random.randint(50, 200, size=12)

# Criando figura com 2 gráficos (1 linha, 1 barra)
fig, axes = plt.subplots(1, 2, figsize=(14,5))  # 1 linha, 2 colunas

# ---------- Gráfico 1: Linha ----------
axes[0].plot(meses, vendas, marker='o', color='blue', linestyle='-', label='Vendas')
axes[0].set_title("Gráfico de Linha")
axes[0].set_xlabel("Mês")
axes[0].set_ylabel("Vendas (mil R$)")
axes[0].legend()
axes[0].grid(True)

# ---------- Gráfico 2: Barra ----------
axes[1].bar(meses, vendas, color='green', label='Vendas')
axes[1].set_title("Gráfico de Barra")
axes[1].set_xlabel("Mês")
axes[1].set_ylabel("Vendas (mil R$)")
axes[1].legend()
axes[1].grid(axis='y')

# Ajustando layout para não sobrepor elementos
plt.tight_layout()
plt.show()
```

## EXPLICAÇÕES IMPORTANTES:
* `fig` → representa **a figura inteira** (toda a janela do gráfico).
* `axes` → lista ou array de **gráficos individuais** que você pode editar separadamente.
* `plt.tight_layout()` → ajusta automaticamente espaços entre os gráficos para evitar sobreposição.
* Você pode criar layouts mais complexos, por exemplo:

```python
fig, axes = plt.subplots(2, 2, figsize=(12,8))  # 2x2 gráficos
```


