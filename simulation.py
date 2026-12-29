import pybullet as p
import pybullet_data
import time
import constants as c
from world import WORLD
from robot import ROBOT

class SIMULATION:

    def __init__(self, directOrGUI, solutionID):
        
        if directOrGUI == "DIRECT":
            self.physicsClient = p.connect(p.DIRECT)
        else:
            self.physicsClient = p.connect(p.GUI)
        
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        # p.configureDebugVisualizer(p.COV_ENABLE_GUI,0)
        p.setGravity(0,0, c.gravity)
        
        self.world = WORLD()
        self.robot = ROBOT(solutionID)
        self.directOrGUI = directOrGUI

    def Run(self):
        for i in range(c.steps):
            p.stepSimulation()
            self.robot.Sense(i)
            self.robot.Think()
            self.robot.Act()
            if self.directOrGUI != "DIRECT":
                time.sleep(c.sleepTime)
        # print("Final position: ", p.getBasePositionAndOrientation(self.robot.robotId)[0][0])

    def Get_Fitness(self):
        self.robot.Get_Fitness()

    def __del__(self):
        
        p.disconnect()