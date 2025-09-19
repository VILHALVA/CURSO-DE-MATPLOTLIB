import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# ---------- Encontrando máximos e mínimos ----------
max_y1_idx = y1.argmax()
min_y1_idx = y1.argmin()
max_y2_idx = y2.argmax()
min_y2_idx = y2.argmin()

# ---------- Criando a figura ----------
plt.figure(figsize=(12,6))

# Linha 1: Seno
plt.plot(x, y1, color='red', linestyle='-', linewidth=2, label='Seno')
plt.scatter(x[max_y1_idx], y1[max_y1_idx], color='gold', s=100, label='Máx Seno')
plt.scatter(x[min_y1_idx], y1[min_y1_idx], color='blue', s=100, label='Mín Seno')

# Linha 2: Cosseno
plt.plot(x, y2, color='green', linestyle='--', linewidth=2, label='Cosseno')
plt.scatter(x[max_y2_idx], y2[max_y2_idx], color='orange', s=100, label='Máx Cosseno')
plt.scatter(x[min_y2_idx], y2[min_y2_idx], color='purple', s=100, label='Mín Cosseno')

# ---------- Personalização ----------
plt.title("Gráfico de Linha Avançado", fontsize=16, fontweight='bold')
plt.xlabel("Eixo X", fontsize=12)
plt.ylabel("Eixo Y", fontsize=12)
plt.grid(True, linestyle=':', color='gray', alpha=0.7)
plt.legend()
plt.xlim(0, 10)
plt.ylim(-1.5, 1.5)

# Anotações dos pontos extremos
plt.annotate(f'Máx Seno: {y1[max_y1_idx]:.2f}', 
             xy=(x[max_y1_idx], y1[max_y1_idx]),
             xytext=(x[max_y1_idx]+0.5, y1[max_y1_idx]+0.2),
             arrowprops=dict(facecolor='black', arrowstyle='->'))

plt.annotate(f'Mín Seno: {y1[min_y1_idx]:.2f}', 
             xy=(x[min_y1_idx], y1[min_y1_idx]),
             xytext=(x[min_y1_idx]-1, y1[min_y1_idx]-0.3),
             arrowprops=dict(facecolor='black', arrowstyle='->'))

plt.annotate(f'Máx Cosseno: {y2[max_y2_idx]:.2f}', 
             xy=(x[max_y2_idx], y2[max_y2_idx]),
             xytext=(x[max_y2_idx]-1, y2[max_y2_idx]+0.2),
             arrowprops=dict(facecolor='black', arrowstyle='->'))

plt.annotate(f'Mín Cosseno: {y2[min_y2_idx]:.2f}', 
             xy=(x[min_y2_idx], y2[min_y2_idx]),
             xytext=(x[min_y2_idx]-1, y2[min_y2_idx]-0.3),
             arrowprops=dict(facecolor='black', arrowstyle='->'))

# ---------- Exibir gráfico ----------
plt.show()
