import numpy as np
import Robot
import Ball
class Vision:
    def getPoseRobot(self, robot: Robot):
        x = np.random.rand(0, 150)
        y = np.random.rand(0, 130)
        theta = np.random.rand(-np.pi, np.pi)
        return x, y, theta

    def getPoseBall(self, ball: Ball):
        x = np.random.rand(0, 150)
        y = np.random.rand(0, 130)
        return x, y
    