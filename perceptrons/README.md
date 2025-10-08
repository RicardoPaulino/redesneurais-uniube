# Perceptron — Exemplo e como subir no GitHub

Este documento explica, de forma direta, o que é um perceptron, o papel do **bias** e do **limiar**, traz exemplos em Python (porta AND e OR), mostra como gerar gráficos e como subir o projeto em um repositório no GitHub.

---

## 1. O que é um Perceptron

Um **perceptron** é a unidade básica de uma rede neural artificial — um classificador linear que recebe entradas, aplica pesos, soma um bias e passa por uma função de ativação (tipicamente uma função degrau em perceptrons clássicos).

Fórmula:

[
z = \sum_{i=1}^{n} w_i x_i + b
]

Onde:

* `w_i` são os pesos;
* `x_i` são as entradas;
* `b` é o **bias** (viés) — age como um deslocamento/intercepto;
* A saída `y` é `f(z)` onde `f` é a função de ativação (por exemplo, degrau).

## 2. Bias e Limiar (threshold)

* **Bias (b)**: desloca o valor de ativação para cima ou para baixo. Sem bias, a fronteira de decisão sempre passaria pela origem.
* **Limiar (θ)**: na versão clássica com função degrau, você compararia `z` com um limiar `θ`. Em geral usamos o bias para incorporar esse limiar — ou seja, `b = -θ` e mantemos a condição `z >= 0`.

Exemplo conceitual:

* Se `b = -1`, isso é equivalente a ter `θ = 1` e comparar `z` com `0` após a soma.

## 3. Exemplo simples em Python (porta AND)

Crie um arquivo `perceptron.py` com o conteúdo abaixo.

```python
# perceptron.py

def perceptron(x1, x2, w1=0.6, w2=0.6, b=-1):
    """Perceptron simples com função degrau.
    Retorna 1 se w1*x1 + w2*x2 + b >= 0, senão 0.
    """
    z = w1 * x1 + w2 * x2 + b
    return 1 if z >= 0 else 0

if __name__ == '__main__':
    entradas = [(0,0), (0,1), (1,0), (1,1)]
    for x1, x2 in entradas:
        print(f"{x1} AND {x2} = {perceptron(x1, x2)}")
```

Teste executando:

```bash
python perceptron.py
```

Saída esperada:

```
0 AND 0 = 0
0 AND 1 = 0
1 AND 0 = 0
1 AND 1 = 1
```

## 4. Gerando um gráfico da fronteira de decisão (AND)

Podemos visualizar os pontos da porta lógica AND e a fronteira de decisão do perceptron.

Crie um arquivo `plot_perceptron.py`:

```python
import matplotlib.pyplot as plt

def perceptron(x1, x2, w1=0.6, w2=0.6, b=-1):
    z = w1*x1 + w2*x2 + b
    return 1 if z >= 0 else 0

if __name__ == "__main__":
    entradas = [(0,0), (0,1), (1,0), (1,1)]
    saidas = [perceptron(x1, x2) for x1, x2 in entradas]

    # Plot pontos
    for (x1, x2), y in zip(entradas, saidas):
        if y == 1:
            plt.scatter(x1, x2, color="blue", marker="o", s=100, label="Saída 1" if "Saída 1" not in plt.gca().get_legend_handles_labels()[1] else "")
        else:
            plt.scatter(x1, x2, color="red", marker="x", s=100, label="Saída 0" if "Saída 0" not in plt.gca().get_legend_handles_labels()[1] else "")

    # Fronteira de decisão
    w1, w2, b = 0.6, 0.6, -1
    x_vals = [0, 1]
    y_vals = [(-b - w1*x)/w2 for x in x_vals]
    plt.plot(x_vals, y_vals, 'k--', label="Fronteira de decisão")

    # Ajustes
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.title("Perceptron - Porta AND")
    plt.legend()
    plt.grid(True)
    plt.show()
```

---

## 5. Exemplo em Python (porta OR)

Crie um arquivo `perceptron_OR.py`:

```python
import matplotlib.pyplot as plt

def perceptron(x1, x2, w1=0.6, w2=0.6, b=-0.5):
    """Perceptron simples para porta lógica OR"""
    z = w1*x1 + w2*x2 + b
    return 1 if z >= 0 else 0

if __name__ == "__main__":
    entradas = [(0,0), (0,1), (1,0), (1,1)]
    saidas = [perceptron(x1, x2) for x1, x2 in entradas]

    # Exibir resultados no console
    for (x1, x2), y in zip(entradas, saidas):
        print(f"{x1} OR {x2} = {y}")

    # Plot pontos
    for (x1, x2), y in zip(entradas, saidas):
        if y == 1:
            plt.scatter(x1, x2, color="blue", marker="o", s=100, label="Saída 1" if "Saída 1" not in plt.gca().get_legend_handles_labels()[1] else "")
        else:
            plt.scatter(x1, x2, color="red", marker="x", s=100, label="Saída 0" if "Saída 0" not in plt.gca().get_legend_handles_labels()[1] else "")

    # Fronteira de decisão
    w1, w2, b = 0.6, 0.6, -0.5
    x_vals = [0, 1]
    y_vals = [(-b - w1*x)/w2 for x in x_vals]
    plt.plot(x_vals, y_vals, 'k--', label="Fronteira de decisão")

    # Ajustes
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.title("Perceptron - Porta OR")
    plt.legend()
    plt.grid(True)
    plt.show()
```

Executando:

```bash
python perceptron_OR.py
```

Saída esperada no console:

```
0 OR 0 = 0
0 OR 1 = 1
1 OR 0 = 1
1 OR 1 = 1
```

E será exibido um gráfico com os pontos da porta OR e a reta de separação.

---

## 6. Instalando o matplotlib

Para gerar gráficos, instale a biblioteca `matplotlib`.

### Instalação global

```bash
pip install matplotlib
```

### Usando ambiente virtual (recomendado)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

# Instalar matplotlib
pip install matplotlib
```

Verifique a instalação:

```bash
python -m pip show matplotlib
```

---

## 7. Estrutura sugerida do repositório

```
perceptron-example/
├── perceptron.py          <- porta AND
├── plot_perceptron.py     <- gráfico AND
├── perceptron_OR.py       <- porta OR com gráfico
├── PERCEPTRON.md          <- este arquivo
├── README.md              <- descrição curta do projeto
└── .gitignore
```

### .gitignore sugerido (mínimo)

```
__pycache__/
*.pyc
.env
venv/
```

---

## 8. Passo a passo para subir no GitHub

1. Crie o repositório no GitHub (via site) com nome, por exemplo, `perceptron-example`.
2. No seu terminal, dentro da pasta do projeto local:

```bash
# inicializar git
git init

# adicionar arquivos
git add .

# primeiro commit
git commit -m "Add perceptron examples (AND e OR)"

# adicionar remoto (substitua <USER> e <REPO>)
git remote add origin https://github.com/<USER>/<REPO>.git

# enviar para a branch principal
git branch -M main
git push -u origin main
```

> Se preferir usar SSH, substitua a URL do remoto por `git@github.com:<USER>/<REPO>.git`.

---

## 9. Observações finais

* Um perceptron resolve apenas problemas linearmente separáveis (AND, OR). XOR precisa ao menos de uma camada oculta (MLP).
* Experimente variar pesos e bias para ver como a fronteira muda.
* Os gráficos ajudam a visualizar como o perceptron divide o espaço de entrada.

---
