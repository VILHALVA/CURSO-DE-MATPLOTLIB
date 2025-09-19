import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
         "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
vendas = np.random.randint(50, 200, size=12)
lucros = np.random.randint(20, 100, size=12)

# ---------- Criando subplots ----------
fig, axes = plt.subplots(2, 2, figsize=(14,10))

# ---------- Gráfico 1: Linha com estilo 'ggplot' ----------
with plt.style.context('ggplot'):  
    axes[0,0].plot(meses, vendas, marker='o', color='blue', linewidth=2, label='Vendas')
    axes[0,0].plot(meses, lucros, marker='s', color='orange', linestyle='--', linewidth=2, label='Lucros')
    axes[0,0].set_title("Linha - Estilo GGPlot")
    axes[0,0].legend()
    axes[0,0].grid(True)

# ---------- Gráfico 2: Barra com estilo 'bmh' ----------
with plt.style.context('bmh'):
    axes[0,1].bar(meses, vendas, color='green', label='Vendas')
    axes[0,1].bar(meses, lucros, color='purple', alpha=0.6, label='Lucros')
    axes[0,1].set_title("Barra - Estilo BMH")
    axes[0,1].legend()
    axes[0,1].grid(axis='y')

# ---------- Gráfico 3: Pizza com estilo 'fivethirtyeight' ----------
with plt.style.context('fivethirtyeight'):
    explode = [0.05]*12
    axes[1,0].pie(vendas, labels=meses, autopct="%1.1f%%", startangle=90, explode=explode, shadow=True)
    axes[1,0].set_title("Pizza - Estilo Fivethirtyeight")

# ---------- Gráfico 4: Scatter com estilo 'dark_background' ----------
with plt.style.context('dark_background'):
    axes[1,1].scatter(meses, vendas, color='cyan', s=100, label='Vendas')
    axes[1,1].scatter(meses, lucros, color='magenta', s=100, label='Lucros')
    axes[1,1].set_title("Scatter - Estilo Dark Background")
    axes[1,1].legend()
    axes[1,1].grid(True, linestyle=':', alpha=0.7)

# ---------- Ajustando layout ----------
plt.tight_layout()
plt.show()
