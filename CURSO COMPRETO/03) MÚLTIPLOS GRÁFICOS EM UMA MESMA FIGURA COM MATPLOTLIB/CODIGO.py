import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
meses = np.array(["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
                  "Jul", "Ago", "Set", "Out", "Nov", "Dez"])
vendas = np.random.randint(50, 200, size=12)

# ---------- Criando figura com 4 subplots ----------
fig, axes = plt.subplots(2, 2, figsize=(14,10))  # 2 linhas x 2 colunas

# ---------- Gráfico 1: Linha ----------
axes[0,0].plot(meses, vendas, marker='o', color='blue', linestyle='-', label='Vendas')
axes[0,0].set_title("Gráfico de Linha")
axes[0,0].set_xlabel("Mês")
axes[0,0].set_ylabel("Vendas (mil R$)")
axes[0,0].legend()
axes[0,0].grid(True)

# ---------- Gráfico 2: Barra ----------
axes[0,1].bar(meses, vendas, color='green', label='Vendas')
axes[0,1].set_title("Gráfico de Barra")
axes[0,1].set_xlabel("Mês")
axes[0,1].set_ylabel("Vendas (mil R$)")
axes[0,1].legend()
axes[0,1].grid(axis='y')

# ---------- Gráfico 3: Pizza ----------
axes[1,0].pie(vendas, labels=meses, autopct="%1.1f%%", startangle=90)
axes[1,0].set_title("Distribuição Percentual das Vendas")

# ---------- Gráfico 4: Scatter ----------
axes[1,1].scatter(meses, vendas, color='red', s=100, label='Vendas')
axes[1,1].set_title("Gráfico de Dispersão")
axes[1,1].set_xlabel("Mês")
axes[1,1].set_ylabel("Vendas (mil R$)")
axes[1,1].legend()
axes[1,1].grid(True)

# ---------- Ajustando layout ----------
plt.tight_layout()
plt.show()
