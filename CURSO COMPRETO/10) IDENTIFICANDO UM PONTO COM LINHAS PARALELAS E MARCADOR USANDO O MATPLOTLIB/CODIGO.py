import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

# ---------- Pontos importantes ----------
# Seno: máximo e mínimo
max_y1_idx = y1.argmax()
min_y1_idx = y1.argmin()
points_y1 = [(max_y1_idx, 'Máx Seno'), (min_y1_idx, 'Mín Seno')]

# Cosseno: máximo e mínimo
max_y2_idx = y2.argmax()
min_y2_idx = y2.argmin()
points_y2 = [(max_y2_idx, 'Máx Cosseno'), (min_y2_idx, 'Mín Cosseno')]

# ---------- Criando subplots ----------
fig, axes = plt.subplots(1, 2, figsize=(14,5))

# ---------- Gráfico 1: Seno ----------
axes[0].plot(x, y1, color='blue', linewidth=2, label='Seno')
for idx, label in points_y1:
    axes[0].scatter(x[idx], y1[idx], color='red', s=100, zorder=5)
    axes[0].axhline(y=y1[idx], color='red', linestyle='--', linewidth=1)
    axes[0].axvline(x=x[idx], color='red', linestyle='--', linewidth=1)
    axes[0].annotate(f"{label}: ({x[idx]:.2f}, {y1[idx]:.2f})",
                     xy=(x[idx], y1[idx]),
                     xytext=(x[idx]+0.5, y1[idx]+0.2 if y1[idx]>0 else y1[idx]-0.4),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     fontsize=10)
axes[0].set_title("Seno com Pontos Destacados")
axes[0].set_xlabel("Eixo X")
axes[0].set_ylabel("Eixo Y")
axes[0].grid(True)
axes[0].legend()

# ---------- Gráfico 2: Cosseno ----------
axes[1].plot(x, y2, color='green', linewidth=2, label='Cosseno')
for idx, label in points_y2:
    axes[1].scatter(x[idx], y2[idx], color='orange', s=100, zorder=5)
    axes[1].axhline(y=y2[idx], color='orange', linestyle='--', linewidth=1)
    axes[1].axvline(x=x[idx], color='orange', linestyle='--', linewidth=1)
    axes[1].annotate(f"{label}: ({x[idx]:.2f}, {y2[idx]:.2f})",
                     xy=(x[idx], y2[idx]),
                     xytext=(x[idx]+0.5, y2[idx]+0.2 if y2[idx]>0 else y2[idx]-0.4),
                     arrowprops=dict(facecolor='black', arrowstyle='->'),
                     fontsize=10)
axes[1].set_title("Cosseno com Pontos Destacados")
axes[1].set_xlabel("Eixo X")
axes[1].set_ylabel("Eixo Y")
axes[1].grid(True)
axes[1].legend()

# ---------- Ajustando layout ----------
plt.tight_layout()
plt.show()
