import pyrosim.pyrosim as pyrosim

pyrosim.Start_SDF("boxes.sdf")

for i in range(5):
    for j in range(5):
        
        length=1
        width=1
        height=1

        x = i
        y = j
#        top = 0

        for k in range(10):
            z = height / 2 + k
            pyrosim.Send_Cube(name="Box" + str(i) + str(j) + str(k), pos=[x,y,z] , size=[length,width,height])
#            top += height
            length = length*0.9
            width = width*0.9
            height = height*0.9

pyrosim.End()