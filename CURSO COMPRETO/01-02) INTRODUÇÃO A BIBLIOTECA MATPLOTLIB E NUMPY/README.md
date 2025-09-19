# INTRODUÇÃO A BIBLIOTECA MATPLOTLIB E NUMPY
## O QUE É NUMPY?
* **NumPy (Numerical Python)** é uma biblioteca fundamental para **cálculos numéricos** em Python.
* Seu principal recurso é o **array multidimensional** (chamado `ndarray`), que é muito mais rápido e eficiente do que listas comuns do Python.
* Com ele você pode:

  * Fazer **operações matemáticas e estatísticas** em grandes volumes de dados.
  * Criar **matrizes, vetores e tensores**.
  * Trabalhar com **álgebra linear, transformadas de Fourier e geração de números aleatórios**.

👉 Exemplo rápido com NumPy:

```python
import numpy as np

# Criando um array NumPy
arr = np.array([1, 2, 3, 4, 5])

# Operações matemáticas vetorizadas
print(arr * 2)   # Multiplica cada elemento por 2
print(arr.mean()) # Média
print(arr.std())  # Desvio padrão
```

## O QUE É MATPLOTLIB?
* **Matplotlib** é a biblioteca padrão do Python para **visualização de dados**.
* Foi criada para permitir gráficos semelhantes aos do **MATLAB**.
* Permite criar:

  * Gráficos de **linha, barras, pizza, dispersão, histogramas** e muito mais.
  * Visualizações **2D e 3D**.
  * Gráficos altamente **personalizáveis** (cores, estilos, legendas, títulos, subplots).

👉 Exemplo rápido com Matplotlib:

```python
import matplotlib.pyplot as plt

# Dados
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Criando gráfico de linha
plt.plot(x, y, marker="o", color="blue", label="Exemplo")

plt.title("Gráfico Simples com Matplotlib")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.legend()
plt.show()
```

## COMO NUMPY E MATPLOTLIB TRABALHAM JUNTOS?
Na prática, as duas bibliotecas se complementam:

* O **NumPy** gera e manipula os dados de forma rápida e eficiente.
* O **Matplotlib** transforma esses dados em **gráficos** para melhor visualização.

👉 Exemplo combinando os dois:

```python
import numpy as np
import matplotlib.pyplot as plt

# Criando dados com NumPy
x = np.linspace(0, 10, 100)   # 100 pontos entre 0 e 10
y = np.sin(x)                 # Função seno

# Plotando com Matplotlib
plt.plot(x, y, color="red", label="Seno")
plt.title("Função Seno usando NumPy + Matplotlib")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.legend()
plt.show()
```



