class Ball:
    def __init__(self):
        self.xPos = 0
        self.yPos = 0
    
    def getxPos(self):
        return self.xPos
    
    def setxPos(self, Valor):
        self.xPos = Valor

    def getyPos(self):
        return self.yPos
    
    def setyPos(self, Valor):
        self.yPos = Valor
    
    def setPose(self,x,y):
        self.xPos=x
        self.yPos=y

def main():
    bola = Ball()
    
    

if __name__ == "__main__":
    main()