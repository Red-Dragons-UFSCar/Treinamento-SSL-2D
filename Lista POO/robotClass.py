class Robot:
    def __init__(self, xPos=0, yPos=0, theta=0, L=7.5, R=3.5):
        self.xPos = xPos
        self.yPos = yPos
        self.theta = theta
        self.L = L
        self.R = R

    # Métodos Getters e Setters
    def getXPos(self):
        return self.xPos

    def setXPos(self, xPos):
        self.xPos = xPos

    def getYPos(self):
        return self.yPos

    def setYPos(self, yPos):
        self.yPos = yPos

    def getTheta(self):
        return self.theta

    def setTheta(self, theta):
        self.theta = theta

    def getL(self):
        return self.L

    def setL(self, L):
        self.L = L

    def getR(self):
        return self.R

    def setR(self, R):
        self.R = R

    #setPose
    def setPose(self, xPos, yPos, theta):
        self.xPos = xPos
        self.yPos = yPos
        self.theta = theta
    