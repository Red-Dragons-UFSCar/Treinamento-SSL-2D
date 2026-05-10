class Ball:
    # Construtor
    def __init__(self):
        self._xPos = 0.0
        self._yPos = 0.0

    # Métodos Getters e Setter
    def get_xPos(self):
        return self._xPos
    
    def set_xPos(self, valor):
        self._xPos = valor
    
    def get_yPos(self):
        return self._yPos
    
    def set_yPos(self, valor):
        self._yPos = valor
    
    # Método 'setPose'
    def setPose(self, x, y):
        self._xPos = x
        self._yPos = y

def main():
    my_ball = Ball()

    my_ball.set_xPos(1.75)
    my_ball.set_yPos(0)

    print(f"Posição da bola: ({my_ball.get_xPos()}, {my_ball.get_yPos()})")


if __name__ == "__main__":
    main()
    
        