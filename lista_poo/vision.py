import numpy as np

class Vision:
    def getPoseRobot(self):
        x = np.random.uniform(0, 150)
        y = np.random.uniform(0, 130)
        theta = np.random.uniform(-np.pi, np.pi)
        return x, y, theta
    
    def getPoseBall(self):
        x = np.random.uniform(0, 150)
        y = np.random.uniform(0, 130)
        return x, y
    
def main():
    vision = Vision();

    # testando a captura do robô
    rx, ry, rt = vision.getPoseRobot()
    print(f"Visão detectou o Robô em: x={rx:.2f}, y={ry:.2f}, theta={rt:.2f}")

    # testando a captura da bola
    bx, by = vision.getPoseBall()
    print(f"Visão detectou bola em: x={bx:.2f}, y={by:.2f}")
    
# teste da classe
if __name__ == "__main__":
    main()
    