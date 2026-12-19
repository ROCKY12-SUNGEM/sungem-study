import pybullet as p
import pybullet_data


class Environment:
    def __init__(self, gui=True):
        self.client = p.connect(p.GUI if gui else p.DIRECT)
        if self.client < 0:
            raise RuntimeError("PyBullet connection failed.")
        try:
            p.setAdditionalSearchPath(pybullet_data.getDataPath(), physicsClientId=self.client)
            p.setGravity(0, 0, -9.81, physicsClientId=self.client)
            p.setTimeStep(1/240, physicsClientId=self.client)
            p.loadURDF("plane.urdf", physicsClientId=self.client)
            if gui:
                p.resetDebugVisualizerCamera(1.35, 45, -25, (0.35, 0, 0.4),
                                             physicsClientId=self.client)
        except Exception:
            self.close()
            raise

    def step(self, steps=8):
        for _ in range(steps):
            p.stepSimulation(physicsClientId=self.client)

    def close(self):
        if p.isConnected(self.client):
            p.disconnect(self.client)
