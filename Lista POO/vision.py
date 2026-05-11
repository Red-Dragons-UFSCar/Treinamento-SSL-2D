import numpy as np
from numpy import pi
from robotClass import Robot
from ballClass import Ball

class Vision:

    #getPoseRobot
    def getPoseRobot(self):

        x = np.random.uniform(0, 150)
        y = np.random.uniform(0, 130)
        theta = np.random.uniform(-pi, pi)

        return (x, y, theta)

    #getPoseBall
    def getPoseBall(self):

        x = np.random.uniform(0, 150)
        y = np.random.uniform(0, 130)

        return (x, y)