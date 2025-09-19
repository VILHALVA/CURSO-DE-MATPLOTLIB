import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
         "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
vendas = np.random.randint(50, 200, size=12)

# ---------- Identificando maior e menor venda ----------
maior_idx = vendas.argmax()
menor_idx = vendas.argmin()

# ---------- Criando figura ----------
fig, axes = plt.subplots(2, 2, figsize=(14,10))

# ---------- Gráfico 1: Linha ----------
axes[0,0].plot(meses, vendas, marker='o', color='blue', linestyle='-')
axes[0,0].scatter(meses[maior_idx], vendas[maior_idx], color='gold', s=150, label='Maior Venda')
axes[0,0].scatter(meses[menor_idx], vendas[menor_idx], color='red', s=150, label='Menor Venda')
axes[0,0].set_title("Gráfico de Linha com Destaques")
axes[0,0].set_xlabel("Mês")
axes[0,0].set_ylabel("Vendas (mil R$)")
axes[0,0].legend()
axes[0,0].grid(True)
axes[0,0].annotate(f"{vendas[maior_idx]}", xy=(maior_idx, vendas[maior_idx]),
                   xytext=(maior_idx, vendas[maior_idx]+10),
                   ha='center', color='gold', fontweight='bold')
axes[0,0].annotate(f"{vendas[menor_idx]}", xy=(menor_idx, vendas[menor_idx]),
                   xytext=(menor_idx, vendas[menor_idx]-15),
                   ha='center', color='red', fontweight='bold')

# ---------- Gráfico 2: Barra ----------
cores = ['green']*12
cores[maior_idx] = 'gold'
cores[menor_idx] = 'red'
axes[0,1].bar(meses, vendas, color=cores)
axes[0,1].set_title("Gráfico de Barra com Destaques")
axes[0,1].set_xlabel("Mês")
axes[0,1].set_ylabel("Vendas (mil R$)")
axes[0,1].grid(axis='y')
for i, v in enumerate(vendas):
    axes[0,1].text(i, v + 3, str(v), ha='center', fontweight='bold')

# ---------- Gráfico 3: Pizza ----------
explode = [0.1 if i==maior_idx else 0.05 if i==menor_idx else 0 for i in range(12)]
axes[1,0].pie(vendas, labels=meses, autopct="%1.1f%%", startangle=90, explode=explode, colors=cores)
axes[1,0].set_title("Distribuição Percentual com Destaques")

# ---------- Gráfico 4: Scatter ----------
axes[1,1].scatter(meses, vendas, color='blue', s=100)
axes[1,1].scatter(meses[maior_idx], vendas[maior_idx], color='gold', s=200, label='Maior Venda')
axes[1,1].scatter(meses[menor_idx], vendas[menor_idx], color='red', s=200, label='Menor Venda')
axes[1,1].set_title("Gráfico de Dispersão com Destaques")
axes[1,1].set_xlabel("Mês")
axes[1,1].set_ylabel("Vendas (mil R$)")
axes[1,1].legend()
axes[1,1].grid(True)
for i, v in enumerate(vendas):
    axes[1,1].annotate(str(v), xy=(i, v+5), ha='center', fontweight='bold')

# ---------- Ajustando layout ----------
plt.tight_layout()
plt.show()
