import numpy as np

def ex1_media(a, b):
    return (a + b) / 2

def ex2_rotacionarVetores(X, theta_graus):

    theta = np.radians(theta_graus)

    R = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta),  np.cos(theta)]
    ])

    V = R @ X
    return V

def ex3_projPontoCircunferencia(x, y, r=1, c1=0, c2=0):
    dx = x - c1
    dy = y - c2
    distancia = np.sqrt(dx**2 + dy**2)

    px = c1 + r * (dx / distancia)
    py = c2 + r * (dy / distancia)

    return px, py

def main():
    # Teste da média
    a, b = 5, 10
    print(f"Média de {a} e {b}: {ex1_media(a, b)}")

    # Teste da rotação
    vetor = np.array([1, 0])
    angulo = 90
    vetor_rotacionado = ex2_rotacionarVetores(vetor, angulo)
    print(f"Vetor original: {vetor}, Vetor rotacionado em {angulo}°: {vetor_rotacionado}")

    # Teste da projeção na circunferência
    ponto = (0.3, 0.5)
    px, py = ex3_projPontoCircunferencia(*ponto)
    print(f"Ponto original:  {ponto}")
    print(f"Ponto projetado: ({px:.4f}, {py:.4f})")

if __name__ == "__main__":
    main()