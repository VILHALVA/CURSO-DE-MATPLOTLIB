# MANUAL
## 1. INSTALAÇÃO:
Antes de tudo, precisamos instalar o **Matplotlib** no Python.

👉 No terminal ou prompt de comando:

```bash
pip install matplotlib
```

Se você já usa o **Jupyter Notebook** (muito comum em ciência de dados), pode rodar:

```python
!pip install matplotlib
```

⚠️ Dica: Se estiver usando **Anaconda**, o Matplotlib já vem instalado por padrão.

## 2. CONFIGURAÇÃO DO AMBIENTE:
### OPÇÕES DE AMBIENTE:
* **Jupyter Notebook / JupyterLab** → ótimo para ciência de dados.
* **VS Code** → prático para projetos gerais.
* **PyCharm** → bom para projetos estruturados.

Se estiver no Jupyter, adicione este comando no início do notebook:

```python
%matplotlib inline
```

Isso garante que os gráficos sejam exibidos dentro do notebook.

## 3. PRIMEIRO PROJETO COM MATPLOTLIB:
Aqui vai um exemplo **simples e completo**:

```python
import matplotlib.pyplot as plt

# Dados de exemplo
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Criando o gráfico de linha
plt.plot(x, y, label="Linha", color="blue", marker="o", linestyle="--")

# Adicionando título e rótulos
plt.title("Meu Primeiro Gráfico com Matplotlib")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")

# Exibindo legenda
plt.legend()

# Mostrando o gráfico
plt.show()
```

👉 Esse código gera um **gráfico de linha simples** com marcadores e legenda.

## 4. PRÓXIMOS PASSOS:
Depois do primeiro gráfico, você pode explorar:

* 📊 `plt.bar()` → gráficos de barras.
* 🔵 `plt.scatter()` → gráficos de dispersão.
* 🥧 `plt.pie()` → gráficos de pizza.
* 📈 `plt.hist()` → histogramas.
* 🎨 Personalização → cores, estilos, tamanhos, subplots.


