import pybullet as p
import time
import pybullet_data
import pyrosim.pyrosim as pyrosim
import numpy
import constants as c

physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
# p.configureDebugVisualizer(p.COV_ENABLE_GUI,0)

planeId = p.loadURDF("plane.urdf")
robotId = p.loadURDF("body.urdf")

p.loadSDF("world.sdf")
p.setGravity(0,0, c.gravity)

pyrosim.Prepare_To_Simulate(robotId)

backLegSensorValues = numpy.zeros(c.steps)
frontLegSensorValues = numpy.zeros(c.steps)

x = numpy.linspace(0, 2*numpy.pi, c.steps)
frontLegTargetAngles = c.frontLegAmplitude * numpy.sin(c.frontLegFrequency * x + c.frontLegPhaseOffset)
backLegTargetAngles = c.backLegAmplitude * numpy.sin(c.backLegFrequency * x + c.backLegPhaseOffset)

numpy.save("data/backLegTargetAngles.npy", backLegTargetAngles)
numpy.save("data/frontLegTargetAngles.npy", frontLegTargetAngles)


for i in range(c.steps):
    
    p.stepSimulation()
    
    backLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("BackLeg")
    frontLegSensorValues[i] = pyrosim.Get_Touch_Sensor_Value_For_Link("FrontLeg")
    
    pyrosim.Set_Motor_For_Joint(
        bodyIndex = robotId, 
        jointName = b"Torso_BackLeg", 
        controlMode = p.POSITION_CONTROL, 
        targetPosition = backLegTargetAngles[i],
        maxForce = c.maxForce)

    pyrosim.Set_Motor_For_Joint(
        bodyIndex = robotId, 
        jointName = b"Torso_FrontLeg", 
        controlMode = p.POSITION_CONTROL, 
        targetPosition = frontLegTargetAngles[i],
        maxForce = c.maxForce)
    
    time.sleep(c.sleepTime)

numpy.save("data/backLegSensorValues.npy", backLegSensorValues)
numpy.save("data/frontLegSensorValues.npy", frontLegSensorValues)
print("Distance:", p.getBasePositionAndOrientation(robotId)[0][0])
p.disconnect()