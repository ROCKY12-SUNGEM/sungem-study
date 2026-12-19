import unittest
from src.control.coordinate_mapper import map_hand
from src.control.controller import Controller
from src.vision.gesture import Gesture


class TestControl(unittest.TestCase):
    def test_center(self):
        x, y, z = map_hand([(0.5, 0.5, 0)]*21)
        self.assertAlmostEqual(x, 0.45)
        self.assertAlmostEqual(y, 0)
        self.assertAlmostEqual(z, 0.44)

    def test_clamping(self):
        _, y, z = map_hand([(5, -3, 0)]*21)
        self.assertAlmostEqual(y, -0.32)
        self.assertAlmostEqual(z, 0.68)

    def test_hold(self):
        c = Controller()
        command = c.update([(0.8, 0.2, 0)]*21, Gesture.OPEN)
        self.assertEqual(command.gripper, 0.04)
        self.assertEqual(c.update(None, Gesture.NO_HAND), command)
        self.assertEqual(c.update([(0.1, 0.8, 0)]*21, Gesture.FIST), command)
        self.assertEqual(c.update([(0.5, 0.5, 0)]*21, Gesture.OPEN).gripper, 0.04)

    def test_move_and_reset(self):
        from config.settings import HOME_POSITION
        c = Controller()
        first = c.update([(0.8,0.2,0)]*21, Gesture.POINT)
        self.assertNotEqual(first.position, HOME_POSITION)
        self.assertEqual(first.gripper, 0.04)
        self.assertEqual(c.update(None, Gesture.UNKNOWN), first)
        for _ in range(50):
            command = c.update([(0.5,0.5,0)]*21, Gesture.V_SIGN)
        for actual, expected in zip(command.position, HOME_POSITION):
            self.assertAlmostEqual(actual, expected, places=5)
