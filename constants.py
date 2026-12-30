import numpy

steps = 1000
gravity = -9.8
maxForce = 25
sleepTime = 1/60

frontLegAmplitude = numpy.pi / 8
frontLegFrequency = 10
frontLegPhaseOffset = numpy.pi / 2

backLegAmplitude = numpy.pi / 4
backLegFrequency = 10
backLegPhaseOffset = 0

amplitude = numpy.pi / 4
frequency = 10
phaseOffset = 0

numberOfGenerations = 1
populationSize = 1

numSensorNeurons = 3
numMotorNeurons = 2