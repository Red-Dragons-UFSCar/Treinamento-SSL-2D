class Robot:
    # Construtor com os atributos iniciados conforme o enunciado
    def __init__(self):
        self._xPos = 0.0
        self._yPos = 0.0
        self._theta = 0.0
        self._L = 75.0
        self._R = 35.0
    
    # Métodos Getters e Setters
    def get_xPos(self):
        return self._xPos
    
    def set_xPos(self, valor):
        self._xPos = valor

    def get_yPos(self):
        return self._yPos
    
    def set_yPos(self, valor):
        self._yPos = valor

    # Orientação do robô
    def get_theta(self):
        return self._theta
    
    def set_theta(self, valor):
        self._theta = valor

    # L (distância entre as rodas)
    def get_L(self):
        return self._L
    
    def set_L(self, valor):
        self._L = valor

    # R (raio da roda)
    def get_R(self):
        return self._R
    
    def set_R(self, valor):
        self._R = valor

    # Método 'setPose' -> seta a posição do robô
    def setPose(self, x, y, theta):
        self._xPos = x
        self._yPos = y
        self._theta = theta

def main():
    meu_robo = Robot()
    print(f"Posição inicial: ({meu_robo.get_xPos()}, {meu_robo.get_yPos()}, {meu_robo.get_theta()})")

    meu_robo.setPose(100, 200, 45)
    print(f"Nova posição: ({meu_robo.get_xPos()}, {meu_robo.get_yPos()}, {meu_robo.get_theta()})")

    meu_robo.set_theta(1.57)
    print(f"Nova orientação: {meu_robo.get_theta()}")

    print(f"Nova posição: ({meu_robo.get_xPos()}, {meu_robo.get_yPos()}, {meu_robo.get_theta()})")

# Teste da classe
if __name__ == "__main__":
    main()

