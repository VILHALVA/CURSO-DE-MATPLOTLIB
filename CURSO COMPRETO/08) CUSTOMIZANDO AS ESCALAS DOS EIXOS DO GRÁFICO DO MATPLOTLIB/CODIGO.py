import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
x = np.linspace(1, 100, 100)   # Evitar zero para escala log
y = x**2

# Pontos importantes para destaque
pontos = [10, 50, 90]
valores = y[[9, 49, 89]]  # índices correspondentes

# ---------- Criando figura ----------
plt.figure(figsize=(12,6))

# Gráfico principal
plt.plot(x, y, color='blue', linewidth=2, label='y = x²')

# Destacando pontos importantes
plt.scatter(pontos, valores, color='red', s=100, zorder=5)
for xi, yi in zip(pontos, valores):
    plt.annotate(f"({xi},{yi})", xy=(xi, yi), xytext=(xi+2, yi*1.05),
                 arrowprops=dict(facecolor='black', arrowstyle='->'),
                 fontsize=10, fontweight='bold')

# ---------- Customizando eixos ----------
plt.xlim(0, 120)
plt.ylim(0, 12000)
plt.xscale('log')  # eixo X log
plt.yscale('log')  # eixo Y log

# Ticks customizados
plt.xticks([1, 10, 20, 50, 100])
plt.yticks([1, 100, 1000, 5000, 10000])

# ---------- Personalização ----------
plt.title("Gráfico Avançado com Escalas Customizadas", fontsize=16, fontweight='bold')
plt.xlabel("Eixo X (log)", fontsize=12)
plt.ylabel("Eixo Y (log)", fontsize=12)
plt.grid(True, which="both", linestyle="--", alpha=0.7)
plt.legend()

# Mostrar gráfico
plt.show()
