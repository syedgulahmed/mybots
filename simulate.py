import pybullet as p
import time
import pybullet_data

physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
# p.configureDebugVisualizer(p.COV_ENABLE_GUI,0)

planeId = p.loadURDF("plane.urdf")
roboId = p.loadURDF("body.urdf")

p.loadSDF("world.sdf")
p.setGravity(0,0,-9.8)

for i in range(5000):
    p.stepSimulation()
    time.sleep(1/60)
    print(i)

p.disconnect()