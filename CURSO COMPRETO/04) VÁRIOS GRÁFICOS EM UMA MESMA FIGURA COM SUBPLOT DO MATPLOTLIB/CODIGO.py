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
