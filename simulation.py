import pybullet as p
import pybullet_data
import time
import constants as c
from world import WORLD
from robot import ROBOT

class SIMULATION:

    def __init__(self):
        self.physicsClient = p.connect(p.GUI)
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        # p.configureDebugVisualizer(p.COV_ENABLE_GUI,0)
        p.setGravity(0,0, c.gravity)
        
        self.world = WORLD()
        self.robot = ROBOT()

    def Run(self):
        for i in range(c.steps):
            p.stepSimulation()
            self.robot.Sense(i)
            self.robot.Think()
            self.robot.Act(i)
            time.sleep(c.sleepTime)
        print("Final position: ", p.getBasePositionAndOrientation(self.robot.robotId)[0][0])

    def __del__(self):
        
        p.disconnect()