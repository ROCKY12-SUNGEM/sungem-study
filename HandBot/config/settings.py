from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "assets/models/gesture_recognizer.task"
CAMERA_INDEX = 0
FRAME_WIDTH, FRAME_HEIGHT = 640, 480
GESTURE_MIN_SCORE = 0.65
FIST_MIN_SCORE = 0.55
STABLE_FRAMES = 4
SMOOTHING = 0.22
HOME_POSITION = (0.45, 0.0, 0.45)
WORKSPACE_Y = (-0.32, 0.32)
WORKSPACE_Z = (0.20, 0.68)
CAMERA_X_RANGE = (0.15, 0.85)
CAMERA_Y_RANGE = (0.15, 0.85)
