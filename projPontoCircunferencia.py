import numpy as np   

def projPontoCircunferencia(x,y, c1, c2, r):
    vetDir = np.array([x-c1, y-c2])

    dist = np.sqrt(vetDir[1]**2 + vetDir[0]**2)

    projecao = (vetDir/dist)*r + np.array([c1, c2])

    return projecao

def main():
    c1 = 0
    c2 = 0
    r= 1
    x = 4
    y = 4

    proj = projPontoCircunferencia(x,y,c1,c2,r)
    print("Projeção: ", proj)
    


if __name__ == "__main__":
    main()