import math
import pybullet as p
from config.settings import HOME_POSITION


class RobotArm:
    def __init__(self, client):
        self.client = client
        self.body = p.loadURDF("franka_panda/panda.urdf", useFixedBase=True,
                              physicsClientId=client)
        info = [p.getJointInfo(self.body, i, physicsClientId=client)
                for i in range(p.getNumJoints(self.body, physicsClientId=client))]
        names = {j[1].decode(): j[0] for j in info}
        links = {j[12].decode(): j[0] for j in info}
        self.arm = [names[f"panda_joint{i}"] for i in range(1, 8)]
        self.fingers = [names[f"panda_finger_joint{i}"] for i in (1, 2)]
        self.ee = links["panda_grasptarget"]
        self.orientation = p.getQuaternionFromEuler((math.pi, 0, 0))
        self.movable = sorted((j for j in info if j[3] >= 0), key=lambda j: j[3])
        self.lower = [j[8] for j in self.movable]
        self.upper = [j[9] for j in self.movable]
        self.ranges = [hi-lo for lo, hi in zip(self.lower, self.upper)]
        self.solution_index = {j[0]: i for i, j in enumerate(self.movable)}
        rest = [0, -0.5, 0, -2.2, 0, 1.8, 0.8]
        for joint, value in zip(self.arm, rest):
            p.resetJointState(self.body, joint, value, physicsClientId=client)
        for joint in self.fingers:
            p.resetJointState(self.body, joint, 0.04, physicsClientId=client)
        self.move(HOME_POSITION, 0.04)

    def move(self, position, gripper):
        rest = [p.getJointState(self.body, j[0], physicsClientId=self.client)[0]
                for j in self.movable]
        solution = p.calculateInverseKinematics(
            self.body, self.ee, position, self.orientation,
            lowerLimits=self.lower, upperLimits=self.upper,
            jointRanges=self.ranges, restPoses=rest,
            maxNumIterations=80, residualThreshold=1e-4, physicsClientId=self.client)
        targets = [min(self.upper[self.solution_index[j]],
                       max(self.lower[self.solution_index[j]],
                           solution[self.solution_index[j]])) for j in self.arm]
        p.setJointMotorControlArray(self.body, self.arm, p.POSITION_CONTROL,
                                   targetPositions=targets, forces=[87]*7,
                                   physicsClientId=self.client)
        p.setJointMotorControlArray(self.body, self.fingers, p.POSITION_CONTROL,
                                   targetPositions=[gripper]*2, forces=[20]*2,
                                   physicsClientId=self.client)
