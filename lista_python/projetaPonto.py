import numpy as np

def projPontCircunferencia(x, y, r, c1, c2):
    # vetor direção -> do centro até o ponto
    dx = x - c1
    dy = y - c2

    # calcula a distância/tamanho do ponto até o centro
    distancia = np.sqrt(dx**2 + dy**2)

    # normaliza o vetor -> (vetor_direção/distancia)
    dx_normalizado = dx / distancia
    dy_normalizado = dy / distancia

    # ponto projetado
    x_proj = c1 + r * dx_normalizado
    y_proj = c2 + r * dy_normalizado

    # retorna as coordenadas do ponto projetado
    return np.array([x_proj, y_proj])

def main():
    # ponto original
    x = 3
    y = 4

    # circunferencia
    r = 1
    c1 = 0
    c2 = 0

    ponto_proj = projPontCircunferencia(x, y, r, c1, c2)

    print(f"Ponto original: ({x}, {y})")
    print(f"Ponto projetado: ({ponto_proj[0]:.2f}, {ponto_proj[1]:.2f})")


if __name__ == "__main__":
    main()
    