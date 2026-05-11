import math
import numpy as np

#ex 1
def media(a, b):
    return (a + b) / 2

#ex 2
def rotacionarVetor(X, theta):
    theta_rad = math.radians(theta)
    cos_theta = math.cos(theta_rad)
    sin_theta = math.sin(theta_rad)
    
    x_new = X[0] * cos_theta - X[1] * sin_theta
    y_new = X[0] * sin_theta + X[1] * cos_theta
    
    return np.round([x_new, y_new])

#ex 3
def projPontoCircunferencia(ponto, raio, centro):
    dx = ponto[0] - centro[0]
    dy = ponto[1] - centro[1]
    
    distancia = math.sqrt(dx**2 + dy**2)
    
    if distancia == 0:
        return [centro[0] + raio, centro[1]]
    
    escala = raio / distancia
    x_proj = centro[0] + dx * escala
    y_proj = centro[1] + dy * escala
    
    return np.round([x_proj, y_proj])    

#testes
 
if __name__ == "__main__":
    # Teste da função media
    print(media(10, 20))  # Deve retornar 15.0

    # Teste da função rotacionarVetor
    vetor = [1, 0]
    angulo = 90
    print(rotacionarVetor(vetor, angulo)) # Deve retornar  [0, 1]

    # Teste da função projPontoCircunferencia
    ponto = [3, 4]
    raio = 5
    centro = [0, 0]
    print(projPontoCircunferencia(ponto, raio, centro))  # Deve retornar [3, 4]