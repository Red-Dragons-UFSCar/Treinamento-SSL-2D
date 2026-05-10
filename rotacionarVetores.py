import numpy as np
def rotacionarVetores(X, theta_g):
    thetha_r = np.radians(theta_g)

    R = np.array([
        [np.cos(thetha_r), -np.sin(thetha_r)],
        [np.sin(thetha_r), np.cos(thetha_r)]
    ])
    V = R @ X
    return V


def main():

    vet = np.array([1,0])
    ang = 90

    vet_rot = rotacionarVetores(vet, ang)

    print(f"Vetor original: ", vet)
    print(f"Vetor rotacionado: ", vet_rot)

    Teste = np.degrees(np.arctan2(vet_rot[1],vet_rot[0]))
    print(f"Ângulo atual: {Teste} graus")

if __name__ == "__main__":
    main()