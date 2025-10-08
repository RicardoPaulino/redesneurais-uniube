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
