# APLICANDO DIFERENTES ESTILOS NO GRÁFICO DO MATPLOTLIB
A biblioteca oferece uma forma prática de mudar a aparência de todos os gráficos usando **`plt.style.use()`**, além de customizações manuais para cores, linhas, marcadores e temas.

## IMPORTANDO BIBLIOTECAS E CRIANDO DADOS:
```python
import numpy as np
import matplotlib.pyplot as plt

# Dados de exemplo
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
```

## USANDO ESTILOS PREDEFINIDOS DO MATPLOTLIB:
O Matplotlib possui vários estilos prontos. Alguns exemplos:

```python
print(plt.style.available)  # Lista todos os estilos disponíveis
```

Exemplo de estilos populares: `'ggplot'`, `'seaborn'`, `'bmh'`, `'dark_background'`, `'fivethirtyeight'`.

## APLICANDO UM ESTILO:
```python
plt.style.use('seaborn-darkgrid')  # Aplicando estilo global

plt.figure(figsize=(10,5))
plt.plot(x, y1, label='Seno', color='blue', linewidth=2)
plt.plot(x, y2, label='Cosseno', color='red', linestyle='--', linewidth=2)

plt.title("Gráfico com Estilo 'seaborn-darkgrid'", fontsize=14, fontweight='bold')
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.legend()
plt.show()
```

## MUDANDO ESTILOS DINAMICAMENTE:
Você pode **alterar o estilo de um gráfico específico** sem afetar outros gráficos:

```python
with plt.style.context('ggplot'):  # estilo temporário
    plt.figure(figsize=(10,5))
    plt.plot(x, y1, label='Seno', color='purple', linewidth=2)
    plt.plot(x, y2, label='Cosseno', color='orange', linestyle='-.', linewidth=2)
    plt.title("Gráfico com Estilo Temporário 'ggplot'")
    plt.legend()
    plt.show()
```

## PERSONALIZAÇÕES MANUAIS JUNTO COM ESTILOS:
Mesmo usando um estilo, você pode **customizar cores, linhas, marcadores e grid**:

```python
plt.style.use('fivethirtyeight')
plt.figure(figsize=(10,5))
plt.plot(x, y1, color='cyan', linestyle='-', marker='o', markersize=5, label='Seno')
plt.plot(x, y2, color='magenta', linestyle='--', marker='s', markersize=5, label='Cosseno')
plt.title("Gráfico com Estilo 'fivethirtyeight' e Customizações")
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.show()
```

## DICAS IMPORTANTES:
1. `plt.style.use('nome_do_estilo')` → aplica o estilo global a todos os gráficos.
2. `with plt.style.context('nome'):` → aplica estilo apenas temporariamente.
3. Mesmo com estilos, você pode **sobrepor customizações manuais** como cores, linhas, marcadores, grids, títulos e legendas.
4. Combinar estilos predefinidos com customizações dá um **visual mais profissional** aos gráficos.

