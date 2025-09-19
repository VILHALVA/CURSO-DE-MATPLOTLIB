import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
meses = np.array([
    "Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
    "Jul", "Ago", "Set", "Out", "Nov", "Dez"
])
vendas = np.random.randint(50, 200, size=12)  # vendas em milhares

# ---------- Gráfico de linha ----------
plt.figure(figsize=(10,5))
plt.plot(meses, vendas, marker='o', color='blue', linestyle='-', label='Vendas Mensais')
plt.title("Vendas Mensais da Loja")
plt.xlabel("Mês")
plt.ylabel("Vendas (mil R$)")
plt.grid(True)
plt.legend()
plt.show()

# ---------- Gráfico de barras ----------
plt.figure(figsize=(10,5))
plt.bar(meses, vendas, color='green', label='Vendas Mensais')
plt.title("Vendas Mensais da Loja")
plt.xlabel("Mês")
plt.ylabel("Vendas (mil R$)")
plt.grid(axis='y')
plt.legend()
plt.show()

# ---------- Análise dos dados ----------
print(f"Venda total no ano: {vendas.sum()} mil R$")
print(f"Média de vendas mensais: {vendas.mean():.2f} mil R$")
print(f"Mês com maior venda: {meses[vendas.argmax()]} ({vendas.max()} mil R$)")
print(f"Mês com menor venda: {meses[vendas.argmin()]} ({vendas.min()} mil R$)")
