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
            print(i)
        #     backLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("BackLeg")
        #     frontLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("FrontLeg")
    
        #     pyrosim.Set_Motor_For_Joint(
        #         bodyIndex = robotId, 
        #         jointName = b"Torso_BackLeg", 
        #         controlMode = p.POSITION_CONTROL, 
        #         targetPosition = backLegTargetAngles[i],
        #         maxForce = c.maxForce)

        #     pyrosim.Set_Motor_For_Joint(
        #         bodyIndex = robotId, 
        #         jointName = b"Torso_FrontLeg", 
        #         controlMode = p.POSITION_CONTROL, 
        #         targetPosition = frontLegTargetAngles[i],
        #         maxForce = c.maxForce)
    
            time.sleep(c.sleepTime)