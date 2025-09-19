# INSERINDO TEXTO DENTRO DO GRÁFICO MATPLOTLIB
Vamos ver como **inserir texto dentro de um gráfico no Matplotlib**. Isso é útil para destacar informações importantes, adicionar comentários ou valores diretamente nos gráficos.

## IMPORTANDO BIBLIOTECAS E CRIANDO DADOS:
```python
import numpy as np
import matplotlib.pyplot as plt

# Dados de exemplo
x = np.linspace(0, 10, 100)
y = np.sin(x)
```

## INSERINDO TEXTO EM COORDENADAS ESPECÍFICAS:
```python
plt.figure(figsize=(10,5))
plt.plot(x, y, color='blue', label='Seno')

# Inserindo texto em coordenadas (x, y)
plt.text(2, 0.5, "Ponto intermediário", fontsize=12, color='red')

plt.title("Exemplo de Texto dentro do Gráfico")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.legend()
plt.show()
```

> `plt.text(x, y, "texto")` → insere o texto na posição (x, y) do gráfico.

## INSERINDO TEXTO COM COORDENADAS RELATIVAS (AXES FRACTION):
```python
plt.figure(figsize=(10,5))
plt.plot(x, y, color='green', label='Seno')

# Inserindo texto relativo à figura (0 a 1)
plt.text(0.5, 0.9, "Texto relativo à figura", transform=plt.gca().transAxes,
         fontsize=12, color='purple', ha='center')

plt.title("Texto com Coordenadas Relativas")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.legend()
plt.show()
```

> `transform=plt.gca().transAxes` faz com que `(0,0)` seja **canto inferior esquerdo** e `(1,1)` seja **canto superior direito** da área do gráfico.

## INSERINDO ANOTAÇÕES COM SETAS (`ANNOTATE`):
```python
plt.figure(figsize=(10,5))
plt.plot(x, y, color='orange', label='Seno')

# Encontrando ponto máximo
idx_max = y.argmax()
x_max = x[idx_max]
y_max = y[idx_max]

plt.scatter(x_max, y_max, color='red', s=100)
plt.annotate(f"Máximo ({x_max:.2f}, {y_max:.2f})",
             xy=(x_max, y_max),           # coordenada do ponto
             xytext=(x_max+1, y_max+0.2), # posição do texto
             arrowprops=dict(facecolor='black', arrowstyle='->'),
             fontsize=12, color='black')

plt.title("Texto e Anotação com Seta")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.legend()
plt.show()
```

## RESUMO DAS OPÇÕES:
1. `plt.text(x, y, "texto")` → texto em coordenadas do gráfico.
2. `transform=plt.gca().transAxes` → coordenadas relativas à figura (0 a 1).
3. `plt.annotate("texto", xy=(x, y), xytext=(x2, y2), arrowprops=...)` → texto com seta apontando para o ponto.
4. Personalize **cor, tamanho, alinhamento e estilo de fonte** para destacar informações.

