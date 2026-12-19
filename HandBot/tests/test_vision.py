import unittest
from src.vision.gesture import classify, Gesture, GestureDebouncer


class TestVision(unittest.TestCase):
    points = [(0.5, 0.5, 0)] * 21

    def test_model_mapping(self):
        for label, expected in [
            ("Open_Palm", Gesture.OPEN), ("Closed_Fist", Gesture.FIST),
            ("Pointing_Up", Gesture.POINT), ("Victory", Gesture.V_SIGN),
            ("Thumb_Up", Gesture.UNKNOWN), ("None", Gesture.UNKNOWN),
            ("PINCH", Gesture.UNKNOWN),
        ]:
            with self.subTest(label=label):
                self.assertEqual(classify(self.points, label, 0.9), expected)

    def test_unknown(self):
        self.assertEqual(classify(None), Gesture.NO_HAND)
        self.assertEqual(classify([]), Gesture.UNKNOWN)
        self.assertEqual(classify(self.points, "Open_Palm", 0.3), Gesture.UNKNOWN)
        self.assertEqual(classify(self.points, "Closed_Fist", 0.56), Gesture.FIST)

    def test_debounce(self):
        d = GestureDebouncer(3)
        self.assertEqual(d.update(Gesture.OPEN), Gesture.UNKNOWN)
        self.assertEqual(d.update(Gesture.OPEN), Gesture.UNKNOWN)
        self.assertEqual(d.update(Gesture.OPEN), Gesture.OPEN)
        self.assertEqual(d.update(Gesture.FIST), Gesture.FIST)
        self.assertEqual(d.update(Gesture.POINT), Gesture.UNKNOWN)
        self.assertEqual(d.update(Gesture.NO_HAND), Gesture.NO_HAND)
