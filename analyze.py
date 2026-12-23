import numpy
import matplotlib.pyplot

backLegSensorValues = numpy.load("data/backLegSensorValues.npy")
frontLegSensorValues = numpy.load("data/frontLegSensorValues.npy")

# print(backLegSensorValues)
# print(frontLegSensorValues)

# matplotlib.pyplot.plot(backLegSensorValues, label="Back Leg", linewidth=3)
# matplotlib.pyplot.plot(frontLegSensorValues, label="Front Leg")

backLegTargetAngles = numpy.load("data/backLegTargetAngles.npy")
frontLegTargetAngles = numpy.load("data/frontLegTargetAngles.npy")

matplotlib.pyplot.plot(backLegTargetAngles, label="Back Leg", linewidth=3)
matplotlib.pyplot.plot(frontLegTargetAngles, label="Front Leg")

matplotlib.pyplot.legend()
matplotlib.pyplot.show()