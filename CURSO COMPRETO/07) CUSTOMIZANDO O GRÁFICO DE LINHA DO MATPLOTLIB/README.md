# CUSTOMIZANDO O GRÁFICO DE LINHA DO MATPLOTLIB
Vamos ver como **customizar um gráfico de linha** no Matplotlib. A ideia é que você não só plote os dados, mas também **controle cores, estilos, marcadores, legendas e anotações**, deixando o gráfico mais profissional e visualmente agradável.

## IMPORTANDO BIBLIOTECAS E CRIANDO DADOS:
```python
import numpy as np
import matplotlib.pyplot as plt

# Dados de exemplo
x = np.linspace(0, 10, 100)  # 100 pontos entre 0 e 10
y = np.sin(x)                 # função seno
```

## PERSONALIZANDO A LINHA:
```python
plt.figure(figsize=(10,5))  # tamanho da figura

plt.plot(
    x, y,
    color='red',        # cor da linha
    linestyle='--',     # estilo da linha (----, -., :, etc.)
    linewidth=2,        # espessura da linha
    marker='o',         # marcador nos pontos
    markersize=5,       # tamanho do marcador
    markerfacecolor='blue',  # cor interna do marcador
    markeredgewidth=1.5,     # borda do marcador
    label='Seno')       # legenda da linha

# Título e rótulos
plt.title("Gráfico de Linha Customizado", fontsize=16, fontweight='bold')
plt.xlabel("Eixo X", fontsize=12)
plt.ylabel("Eixo Y", fontsize=12)

# Grade, legenda e limites
plt.grid(True, linestyle=':', color='gray', alpha=0.7)
plt.legend()
plt.xlim(0, 10)
plt.ylim(-1.5, 1.5)

# Adicionando anotações
plt.annotate('Pico Máximo', xy=(np.pi/2, 1), xytext=(2, 1.2),
             arrowprops=dict(facecolor='black', arrowstyle='->'),
             fontsize=10, color='black')

# Mostrar gráfico
plt.show()
```


## O QUE ESSE CÓDIGO ENSINA?
1. **Cores e estilos**: `color`, `linestyle`, `linewidth`.
2. **Marcadores**: `marker`, `markersize`, `markerfacecolor`, `markeredgewidth`.
3. **Título e rótulos personalizados**: `fontsize`, `fontweight`.
4. **Grade**: controla estilo e transparência com `linestyle` e `alpha`.
5. **Limites de eixo**: `xlim` e `ylim`.
6. **Anotações com setas**: `plt.annotate()` para destacar pontos importantes.
7. **Legenda**: `label` + `plt.legend()`.

