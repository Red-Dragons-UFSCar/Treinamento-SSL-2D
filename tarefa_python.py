#Exercicios python - treinamento
import numpy as np

#exercicio 1
def media(a, b):
    return (a + b) / 2

#exercicio 2

def rotacionar_vetor(X, angulo_graus):
    
    theta = np.radians(angulo_graus)
    
    R = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta),  np.cos(theta)]
    ])
    
    #(V = R * X)
    V = R @ X
    
    return V

#exercicio 3

def projpt_circunferencia(ponto, centro, raio):
    p = np.array(ponto)
    c = np.array(centro)

    vetor_direcao = p - c
    norma = np.linalg.norm(vetor_direcao)
    
    if norma == 0:
        return c + np.array([raio, 0])
    
    ponto_projetado = c + (vetor_direcao / norma) * raio
    
    return ponto_projetado

#Testes
if __name__ == "__main__":
    # Teste exercício 1
    print(media(10, 20))  # Saída: 15.0

    # Teste exercício 2
    X = np.array([1, 0])
    resultado = rotacionar_vetor(X, 90)
    print(np.round(resultado, 2))  # Saída: [0. 1.]

    # Teste exercício 3
    print(projpt_circunferencia((0, 0), (0, 0), 1))  # Saída: (0.0, 1.0)