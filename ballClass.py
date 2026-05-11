class Ball:
    __xPos: float
    __yPos: float
    
    def __init__(self):
        self.__xPos = 0
        self.__yPos = 0

    def get_xPos(self):
        return self.__xPos
    
    def get_yPos(self):
        return self.__yPos
    
    def set_xPos(self, xPos):
        self.__xPos = xPos
    
    def set_yPos(self, yPos):
        self.__yPos = yPos
        
    def setPose(self, xPos, yPos):
        self.__xPos = xPos
        self.__yPos = yPos
