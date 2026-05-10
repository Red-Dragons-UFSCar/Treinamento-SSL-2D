import matplotlib.pyplot as plt
import numpy as np
from projPontoCircunferencia import projPontoCircunferencia 

def plotPonto(xo, yo, ponto_proj, c1, c2, r):
    theta = np.linspace(0, 2*np.pi, 100)
    plt.plot(c1 + r*np.cos(theta), c2 + r*np.sin(theta), label='Circunferência')
    plt.plot(ponto_proj[0], ponto_proj[1], 'ro', label='Ponto projetado')
    plt.axis('equal')
    plt.legend()
    plt.grid(True)
    plt.legend(loc='upper right')
    plt.show()

c1, c2, r = 0, 0, 1
x, y = 4, 4

ponto = projPontoCircunferencia(x, y, c1, c2, r)

plotPonto(x, y, ponto, c1, c2, r)