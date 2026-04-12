from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from math import factorial

def taylor_young(derivatives, n, a, x_vals):
    result = np.zeros_like(x_vals, dtype=float)
    for k in range(n + 1):
        result += derivatives(k, a) * (x_vals-a)**k / factorial(k)
    return result

def run(derivatives, orders, a):
    root = Path(__file__).parent / "$"
    dx = 3
    tdx = 1
    # Paramètres
    x_min, x_max = a-dx, a+dx

    x_vals = np.linspace(x_min, x_max, 500)

    plt.figure(figsize=(10, 10))
    plt.axhline(0, color='black', linewidth=1)
    plt.axvline(0, color='black', linewidth=1)

    plt.plot(x_vals, derivatives(0, x_vals), linewidth=3, linestyle='--', color='black', label='sin(x)')
    plt.text(x_min-tdx, derivatives(0, x_min), 'sin(x)', color='black')
    plt.axvline(x=a, color='black', linestyle=':', linewidth=.5, label=f'x = {a}')

    colors = ['#E41A1C', '#377EB8', '#4DAF4A', '#984EA3', '#F781BF', '#FF7F00', '#A65628', '#F781BF', '#984EA3', '#377EB8', '#4DAF4A']
    for n in orders:
        y_t = taylor_young(derivatives, n, a, x_vals)
        plt.plot(x_vals, y_t, color=colors[0], label=f'degré {n}')
        plt.text(x_min-tdx, y_t[0], f'order {n}', color=colors[0])
        colors.pop(0)

    plt.savefig(root / 'sinus-taylor-young.svg', format='svg', bbox_inches='tight', dpi=300)

def sinus_derivatives(n, x):
    if n % 4 == 0:
        return np.sin(x)
    elif n % 4 == 1:
        return np.cos(x)
    elif n % 4 == 2:
        return -np.sin(x)
    elif n % 4 == 3:
        return -np.cos(x)

run(sinus_derivatives, [0, 1, 2, 3, 4, 5], 1)
