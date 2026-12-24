import numpy
import constants as c
import pybullet as p
import pyrosim.pyrosim as pyrosim

class MOTOR:

    def __init__(self, jointName):
        self.jointName = jointName
        self.Prepare_To_Act()

    def Prepare_To_Act(self):

        self.amplitude = c.amplitude
        if self.jointName == b"Torso_FrontLeg":
            self.frequency = c.frequency
        else:
            self.frequency = c.frequency / 2
        self.offset = c.phaseOffset
        x = numpy.linspace(0, 2*numpy.pi, c.steps)
        self.motorValues = self.amplitude * numpy.sin(self.frequency * x + self.offset)
    
    def Set_Value(self, robot, t):
        pyrosim.Set_Motor_For_Joint(
            bodyIndex = robot.robotId, 
            jointName = self.jointName, 
            controlMode = p.POSITION_CONTROL, 
            targetPosition = self.motorValues[t],
            maxForce = c.maxForce)

    def Save_Values(self):
        numpy.save("data/" + self.jointName.decode("utf-8") + "TargetAngles.npy", self.motorValues)