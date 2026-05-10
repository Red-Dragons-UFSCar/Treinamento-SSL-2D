class robot:
    def __init__(self):
        self.L=7.5
        self.R=3.5
        self.xPos=0
        self.yPos=0
        self.theta=0 

    def getXPos(self):
        return self.xPos

    def setXPos(self, valor):
        self.xPos = valor

    def getyPos(self):
        return self.yPos

    def setyPos(self, valor):
        self.yPos = valor

    def gettheta(self):
        return self.theta

    def settheta(self, valor):
        self.theta = valor

    def getL(self):
        return self.L

    def settL(self, valor):
        self.L = valor

    def getR(self):
        return self.R

    def setR(self, valor):
        self.R = valor

    def setPose(self, x, y, theta):
        self.xPos = x
        self.yPos = y
        self.theta = theta

def main():
    robo = robot()

if __name__ == "__main__":
    main()