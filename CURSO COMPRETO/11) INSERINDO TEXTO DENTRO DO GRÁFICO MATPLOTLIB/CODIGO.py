import numpy as np
import matplotlib.pyplot as plt

# ---------- Dados ----------
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Escolhendo um ponto para destaque
idx_max = y.argmax()
x_max = x[idx_max]
y_max = y[idx_max]

# ---------- Criando gráfico ----------
plt.style.use('ggplot')  

plt.figure(figsize=(10,5))
plt.plot(x, y, color='blue', linewidth=2, label='Seno')

# Inserindo texto em coordenadas específicas
plt.text(2, 0.5, "Ponto intermediário", fontsize=12, color='red')

# Marcador no ponto máximo
plt.scatter(x_max, y_max, color='purple', s=100, label='Máximo')

# Linhas paralelas (horizontal e vertical)
plt.axhline(y=y_max, color='purple', linestyle='--', linewidth=1)
plt.axvline(x=x_max, color='purple', linestyle='--', linewidth=1)

# Anotação com seta
plt.annotate(f"Máximo: ({x_max:.2f}, {y_max:.2f})",
             xy=(x_max, y_max),
             xytext=(x_max+1, y_max+0.2),
             arrowprops=dict(facecolor='black', arrowstyle='->'),
             fontsize=10)

# Personalização final
plt.title("Inserindo Texto e Marcador no Gráfico", fontsize=14, fontweight='bold')
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.legend()
plt.grid(True)
plt.show()
