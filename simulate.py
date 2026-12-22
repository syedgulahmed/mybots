import pybullet as p
import time
import pybullet_data
import pyrosim.pyrosim as pyrosim
import numpy
import random

physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
# p.configureDebugVisualizer(p.COV_ENABLE_GUI,0)

planeId = p.loadURDF("plane.urdf")
robotId = p.loadURDF("body.urdf")

p.loadSDF("world.sdf")
p.setGravity(0,0,-9.8)

pyrosim.Prepare_To_Simulate(robotId)

backLegSensorValues = numpy.zeros(5000)
frontLegSensorValues = numpy.zeros(5000)
for i in range(5000):
    p.stepSimulation()
    backLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("BackLeg")
    frontLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("FrontLeg")
    pyrosim.Set_Motor_For_Joint(
        bodyIndex = robotId, 
        jointName = b"Torso_BackLeg", 
        controlMode = p.POSITION_CONTROL, 
        targetPosition = random.random() * numpy.pi - numpy.pi/2,
        maxForce = 25)

    pyrosim.Set_Motor_For_Joint(
        bodyIndex = robotId, 
        jointName = b"Torso_FrontLeg", 
        controlMode = p.POSITION_CONTROL, 
        targetPosition = random.random() * numpy.pi - numpy.pi/2,
        maxForce = 25)
    time.sleep(1/60)

numpy.save("data/backLegSensorValues.npy", backLegSensorValues)
numpy.save("data/frontLegSensorValues.npy", frontLegSensorValues)
p.disconnect()