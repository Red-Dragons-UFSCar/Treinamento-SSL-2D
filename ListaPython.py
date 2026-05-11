import numpy as np
import math

def media(a, b):
    media = (a+b)/2
    return media

def rotacionarVetores(x1, y1, theta):
    
    matriz_rotacao = np.array([
        [np.cos(np.radians(theta)), -np.sin(np.radians(theta))],
        [np.sin(np.radians(theta)),  np.cos(np.radians(theta))]
    ])

    vetor = np.array([x1, y1])

    vetor_rotacionado = matriz_rotacao @ vetor

    return vetor_rotacionado


def projPontoCircunferencia(x, y, c1=0, c2=0, r=1):

    vetor_X = x - c1
    vetor_Y = y - c2

    hip = math.sqrt(vetor_X**2 + vetor_Y**2)

    xProj = c1 + r*(vetor_X / hip)
    yProj = c2 + r*(vetor_Y / hip)
    
    return (xProj, yProj)