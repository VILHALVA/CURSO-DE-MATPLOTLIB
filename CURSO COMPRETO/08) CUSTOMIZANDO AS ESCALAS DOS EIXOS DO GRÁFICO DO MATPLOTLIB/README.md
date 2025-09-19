# CUSTOMIZANDO AS ESCALAS DOS EIXOS DO GRÁFICO DO MATPLOTLIB
Vamos falar sobre como **customizar as escalas dos eixos** no Matplotlib. Isso é muito útil para destacar certos intervalos de dados, transformar eixos em escala logarítmica, ou ajustar ticks e labels para melhor visualização.


## IMPORTANDO BIBLIOTECAS E CRIANDO DADOS:
```python
import numpy as np
import matplotlib.pyplot as plt

# Dados de exemplo
x = np.linspace(1, 100, 100)  # Evite zero para escala log
y = x**2
```

## ALTERANDO LIMITES DOS EIXOS:
```python
plt.figure(figsize=(10,5))
plt.plot(x, y, label="x ao quadrado", color='blue')

# Customizando limites
plt.xlim(0, 120)   # Limites do eixo X
plt.ylim(0, 12000) # Limites do eixo Y

plt.title("Gráfico com Limites Customizados")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.legend()
plt.show()
```

## ALTERANDO TICKS E LABELS:
```python
plt.figure(figsize=(10,5))
plt.plot(x, y, color='green')

# Definindo ticks customizados
plt.xticks([0, 20, 40, 60, 80, 100])
plt.yticks([0, 2000, 4000, 6000, 8000, 10000, 12000])

plt.title("Gráfico com Ticks Customizados")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.show()
```

## ESCALAS LOGARÍTMICAS:
```python
plt.figure(figsize=(10,5))
plt.plot(x, y, color='red', label="x²")

# Escala logarítmica nos eixos
plt.xscale('log')   # eixo X log
plt.yscale('log')   # eixo Y log

plt.title("Gráfico com Escala Logarítmica")
plt.xlabel("Eixo X (log)")
plt.ylabel("Eixo Y (log)")
plt.grid(True, which="both", linestyle="--", alpha=0.7)
plt.legend()
plt.show()
```

> 💡 Observação: Para escala logarítmica, **não use zero** nos dados, pois `log(0)` é indefinido.

## DICAS AVANÇADAS:
* Use `plt.xticks()` e `plt.yticks()` para definir **ticks personalizados e labels**.
* `plt.xlim()` e `plt.ylim()` permitem **focar em uma faixa específica** do gráfico.
* `plt.xscale('log')` e `plt.yscale('log')` transformam os eixos em **escala logarítmica**.
* `plt.grid(which='both')` permite aplicar a grade tanto nos ticks maiores quanto menores em escala log.

