from dataclasses import dataclass
from config.settings import HOME_POSITION
from src.vision.gesture import Gesture
from src.control.coordinate_mapper import map_hand
from src.control.filter import EMA


@dataclass(frozen=True)
class RobotCommand:
    position: tuple
    gripper: float  # Each Panda finger travels 0.00 to 0.04 m.


class Controller:
    def __init__(self):
        self.filter = EMA(HOME_POSITION)
        self.gripper = 0.04

    def update(self, points, gesture):
        if points is not None and gesture in (Gesture.OPEN, Gesture.POINT):
            self.filter.update(map_hand(points))
            if gesture == Gesture.OPEN:
                self.gripper = 0.04
        elif gesture == Gesture.V_SIGN:
            self.filter.update(HOME_POSITION)
            self.gripper = 0.04
        return RobotCommand(self.filter.value, self.gripper)
