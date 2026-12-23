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

backLegSensorValues = numpy.zeros(1000)
frontLegSensorValues = numpy.zeros(1000)

frontLegAmplitude = numpy.pi / 8
frontLegFrequency = 10
frontLegPhaseOffset = numpy.pi / 2

backLegAmplitude = numpy.pi / 4
backLegFrequency = 10
backLegPhaseOffset = 0 

x = numpy.linspace(0, 2*numpy.pi, 1000)
frontLegTargetAngles = frontLegAmplitude * numpy.sin(frontLegFrequency * x + frontLegPhaseOffset)
backLegTargetAngles = backLegAmplitude * numpy.sin(backLegFrequency * x + backLegPhaseOffset)

numpy.save("data/backLegTargetAngles.npy", backLegTargetAngles)
numpy.save("data/frontLegTargetAngles.npy", frontLegTargetAngles)


for i in range(1000):
    p.stepSimulation()
    backLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("BackLeg")
    frontLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("FrontLeg")
    pyrosim.Set_Motor_For_Joint(
        bodyIndex = robotId, 
        jointName = b"Torso_BackLeg", 
        controlMode = p.POSITION_CONTROL, 
        targetPosition = backLegTargetAngles[i],
        maxForce = 25)

    pyrosim.Set_Motor_For_Joint(
        bodyIndex = robotId, 
        jointName = b"Torso_FrontLeg", 
        controlMode = p.POSITION_CONTROL, 
        targetPosition = frontLegTargetAngles[i],
        maxForce = 25)
    time.sleep(1/60)

numpy.save("data/backLegSensorValues.npy", backLegSensorValues)
numpy.save("data/frontLegSensorValues.npy", frontLegSensorValues)
print("Distance:", p.getBasePositionAndOrientation(robotId)[0][0])
p.disconnect()