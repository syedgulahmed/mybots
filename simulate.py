# import numpy
# import constants as c

# backLegSensorValues = numpy.zeros(c.steps)
# frontLegSensorValues = numpy.zeros(c.steps)

# x = numpy.linspace(0, 2*numpy.pi, c.steps)
# frontLegTargetAngles = c.frontLegAmplitude * numpy.sin(c.frontLegFrequency * x + c.frontLegPhaseOffset)
# backLegTargetAngles = c.backLegAmplitude * numpy.sin(c.backLegFrequency * x + c.backLegPhaseOffset)

# numpy.save("data/backLegTargetAngles.npy", backLegTargetAngles)
# numpy.save("data/frontLegTargetAngles.npy", frontLegTargetAngles)





# numpy.save("data/backLegSensorValues.npy", backLegSensorValues)
# numpy.save("data/frontLegSensorValues.npy", frontLegSensorValues)
# print("Distance:", p.getBasePositionAndOrientation(robotId)[0][0])
# p.disconnect()

from simulation import SIMULATION

simulation = SIMULATION()
simulation.Run()