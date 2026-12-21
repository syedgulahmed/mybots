import pyrosim.pyrosim as pyrosim

pyrosim.Start_SDF("boxes.sdf")

length=1
width=1
height=1

x = 0
y = 0
top = 0

for i in range(10):
    z = height / 2 + top

    pyrosim.Send_Cube(name="Box" + str(i), pos=[x,y,z] , size=[length,width,height])
    top += height
    length = length*0.9
    width = width*0.9
    height = height*0.9

pyrosim.End()