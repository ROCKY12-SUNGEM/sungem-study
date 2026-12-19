import importlib.util
import unittest


@unittest.skipUnless(importlib.util.find_spec("pybullet"), "PyBullet not installed")
class TestSimulation(unittest.TestCase):
    def test_direct(self):
        from main import simulation
        import pybullet as p
        from math import dist
        env, arm = simulation(gui=False)
        try:
            target = (0.45, 0.15, 0.45)
            arm.move(target, 0.04)
            env.step(480)
            state = p.getLinkState(arm.body, arm.ee, physicsClientId=env.client)
            self.assertLess(dist(target, state[4]), 0.07)
        finally:
            env.close()
