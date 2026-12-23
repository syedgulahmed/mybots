# numpy.save("data/backLegTargetAngles.npy", backLegTargetAngles)
# numpy.save("data/frontLegTargetAngles.npy", frontLegTargetAngles)

# -------for

# numpy.save("data/backLegSensorValues.npy", backLegSensorValues)
# numpy.save("data/frontLegSensorValues.npy", frontLegSensorValues)
# print("Distance:", p.getBasePositionAndOrientation(robotId)[0][0])
# p.disconnect()

from simulation import SIMULATION

simulation = SIMULATION()
simulation.Run()