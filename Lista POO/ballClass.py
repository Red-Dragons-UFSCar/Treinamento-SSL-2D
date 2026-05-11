class Ball:
    def __init__(self, xPos=0, yPos=0):
        self.xPos = xPos
        self.yPos = yPos

    # Métodos Getters e Setters
    def getXPos(self):
        return self.xPos

    def setXPos(self, xPos):
        self.xPos = xPos

    def getYPos(self):
        return self.yPos

    def setYPos(self, yPos):
        self.yPos = yPos

    def setPose(self, xPos, yPos):
        self.xPos = xPos
        self.yPos = yPos