"""Translate four pretrained MediaPipe gestures into robot commands."""
from enum import Enum
from math import isfinite
from config.settings import GESTURE_MIN_SCORE, FIST_MIN_SCORE, STABLE_FRAMES


class Gesture(str, Enum):
    NO_HAND = "NO_HAND"
    OPEN = "OPEN"
    FIST = "FIST"
    POINT = "POINT"
    V_SIGN = "V_SIGN"
    UNKNOWN = "UNKNOWN"


MODEL_MAP = {
    "Open_Palm": Gesture.OPEN,
    "Closed_Fist": Gesture.FIST,
    "Pointing_Up": Gesture.POINT,
    "Victory": Gesture.V_SIGN,
}


def classify(points, label="None", score=0.0):
    if points is None:
        return Gesture.NO_HAND
    if len(points) != 21 or not isfinite(score):
        return Gesture.UNKNOWN
    if label == "Closed_Fist" and score >= FIST_MIN_SCORE:
        return Gesture.FIST
    if score >= GESTURE_MIN_SCORE:
        return MODEL_MAP.get(label, Gesture.UNKNOWN)
    return Gesture.UNKNOWN


class GestureDebouncer:
    def __init__(self, frames=STABLE_FRAMES):
        self.frames = frames
        self.candidate = Gesture.NO_HAND
        self.count = 0

    def update(self, raw):
        if raw in (Gesture.NO_HAND, Gesture.FIST, Gesture.UNKNOWN):
            self.candidate, self.count = raw, 0
            return raw
        if raw != self.candidate:
            self.candidate, self.count = raw, 1
        else:
            self.count += 1
        return raw if self.count >= self.frames else Gesture.UNKNOWN
