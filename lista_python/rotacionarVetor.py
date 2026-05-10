import numpy as np

def rotacionarVetores(vetor_x, angulo_graus):
    # O 'numpy' usa os valores em radiano, etnão tem que converter
    theta_rad = np.radians(angulo_graus)

    # matriz de rotação R
    R = np.array([
        [np.cos(theta_rad), -np.sin(theta_rad)],
        [np.sin(theta_rad), np.cos(theta_rad)]
    ])

    # multiplica a matriz R pelo vetor
    V = np.dot(R, vetor_x)

    return V

def verificarRotacao(vetor_original, vetor_rotacionado):
    # Calcula o ângulo inicial e final em radianos
    # 'arctan2' consegue identificar em qual quadrante o vetor está
    theta_inicial = np.arctan2(vetor_original[1], vetor_original[0])
    theta_final = np.arctan2(vetor_rotacionado[1], vetor_rotacionado[0])

    diferenca_rad = theta_final - theta_inicial

    # volta o resultado de radianos para graus
    diferenca_graus = np.degrees(diferenca_rad)

    # garante que o ângulo esteja num intervalor [-180, 180]
    diferenca_graus = (diferenca_graus + 180) % 360 - 180

    return diferenca_graus

def main():
    vetor = np.array([1, 0])
    angulo = 90

    vetor_final = rotacionarVetores(vetor, angulo)

    print(f"Vetor original: {vetor}")
    print(f"Vetor rotacionado ({angulo}°): {vetor_final.round(2)}")
    print(f"Ângulo de rotação verificado: {verificarRotacao(vetor, vetor_final)}°")


if __name__ == "__main__":
    main()
    
