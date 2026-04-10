import numpy as np
import matplotlib.pyplot as plt

p_vals = list(np.arange(0.1, 2.1, 0.1)) + list(np.arange(3, 11, 1)) + [0, np.inf]

x = np.linspace(-1.2, 1.2, 500)
y = np.linspace(-1.2, 1.2, 500)
X, Y = np.meshgrid(x, y)

n_cols = 10
n_rows = 3
fig, axes = plt.subplots(n_rows, n_cols, figsize=(12, 9))
axes = axes.flatten()

for idx, p in enumerate(p_vals):
    ax = axes[idx]
    
    ax.set_axis_off()
    ax.set_frame_on(False)
    ax.set_aspect('equal')
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)

    if p != 0:    
        if p == np.inf:
            Z = np.maximum(np.abs(X), np.abs(Y))
        else:
            Z = (np.abs(X)**p + np.abs(Y)**p)**(1/p)
    
        ax.contour(X, Y, Z, levels=[1], colors='black', linewidths=1.5)
    
    if p == np.inf:
        text = r'$p=\infty$'
    elif p == 0:
        text = "..."
    elif p == int(p):
        text = f'p={int(p)}'
    else:
        text = f'p={p:.1f}'
        
    ax.text(0, 1.15, text, ha='center', fontsize=24)

for idx in range(len(p_vals), len(axes)):
    axes[idx].set_visible(False)

plt.tight_layout(pad=0.5)
plt.savefig('p_norm_contours_selected.png', dpi=200, facecolor='white')
plt.show()
