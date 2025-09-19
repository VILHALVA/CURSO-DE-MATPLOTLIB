# VÁRIOS GRÁFICOS EM UMA MESMA FIGURA COM SUBPLOT DO MATPLOTLIB
## CONCEITO:
O `subplot` permite dividir a figura em **linhas e colunas** de gráficos, criando múltiplos gráficos organizados na mesma tela.

Sintaxe básica:

```python
plt.subplot(nrows, ncols, index)
```

* `nrows` → número de linhas
* `ncols` → número de colunas
* `index` → posição do gráfico atual (começa em 1, da esquerda para a direita, de cima para baixo)

Cada chamada a `plt.subplot()` **ativa o gráfico correspondente**, permitindo plotar diferentes gráficos nele.

## EXEMPLO PRÁTICO: VENDAS MENSAIS:
```python
import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
         "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
vendas = np.random.randint(50, 200, size=12)

# ---------- Criando múltiplos gráficos ----------
plt.figure(figsize=(14,10))

# Gráfico 1: Linha
plt.subplot(2,2,1)
plt.plot(meses, vendas, marker='o', color='blue')
plt.title("Gráfico de Linha")
plt.xlabel("Mês")
plt.ylabel("Vendas (mil R$)")
plt.grid(True)

# Gráfico 2: Barra
plt.subplot(2,2,2)
plt.bar(meses, vendas, color='green')
plt.title("Gráfico de Barra")
plt.xlabel("Mês")
plt.ylabel("Vendas (mil R$)")
plt.grid(axis='y')

# Gráfico 3: Pizza
plt.subplot(2,2,3)
plt.pie(vendas, labels=meses, autopct="%1.1f%%", startangle=90)
plt.title("Distribuição Percentual")

# Gráfico 4: Scatter
plt.subplot(2,2,4)
plt.scatter(meses, vendas, color='red', s=100)
plt.title("Gráfico de Dispersão")
plt.xlabel("Mês")
plt.ylabel("Vendas (mil R$)")
plt.grid(True)

# Ajustando o layout para não sobrepor elementos
plt.tight_layout()
plt.show()
```

## EXPLICAÇÕES IMPORTANTES:
* `plt.figure(figsize=(14,10))` → define o tamanho da figura completa.
* Cada `plt.subplot(2,2,index)` cria um gráfico individual na **posição index**.
* `plt.tight_layout()` → organiza automaticamente o espaço entre os gráficos.
* Você pode criar grades maiores, como `3x3` ou `2x3`, dependendo da quantidade de gráficos.

