class Robot:
    def __init__(self):
        #construtor
        self._xPos = 0.0
        self._yPos = 0.0
        self._theta = 0.0
        self._L = 7.5
        self._R = 3.5

    #Getters e Setters 
    
    #xPos 
    @property
    def xPos(self):
        return self._xPos

    @xPos.setter
    def xPos(self, valor):
        self._xPos = valor

    #yPos 
    @property
    def yPos(self):
        return self._yPos

    @yPos.setter
    def yPos(self, valor):
        self._yPos = valor

    #theta 
    @property
    def theta(self):
        return self._theta

    @theta.setter
    def theta(self, valor):
        self._theta = valor

    #L 
    @property
    def L(self):
        return self._L

    @L.setter
    def L(self, valor):
        self._L = valor

    #R
    @property
    def R(self):
        return self._R

    @R.setter
    def R(self, valor):
        self._R = valor

    #setPose
    def setPose(self, x, y, theta):
        self.xPos = x
        self.yPos = y
        self.theta = theta    
