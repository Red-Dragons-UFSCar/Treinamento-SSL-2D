class Ball:
    def __init__(self, xPos=0, yPos=0):
        self._xPos = xPos
        self._yPos = yPos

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
        