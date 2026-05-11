class Robot :
    __xPos: float
    __yPos: float
    __theta: float
    __L: float
    __R: float
    
    def __init__(self):
        self.__xPos = 0
        self.__yPos = 0
        self.__theta = 0
        self.__L = 7.5
        self.__R = 3.5

    def get_xPos(self):
        return self.__xPos

    def get_yPos(self):
        return self.__yPos

    def get_theta(self):
        return self.__theta

    def get_L(self):
        return self.__L

    def get_R(self):
        return self.__R
    
    def set_xPos(self, xPos):
        self.__xPos = xPos
    
    def set_yPos(self, yPos):
        self.__yPos = yPos

    def set_theta(self, theta):
        self.__theta = theta

    def set_L(self, L):
        self.__L = L

    def set_R(self, R):
        self.__R = R
        
    def setPose(self, xPos, yPos, theta):
        self.__xPos = xPos
        self.__yPos = yPos
        self.__theta = theta
        
    
