from dataclasses import dataclass
import time
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from config.settings import MODEL_PATH


@dataclass
class Hand:
    image_points: list
    geometry_points: list
    handedness: str
    model_label: str
    model_score: float


class HandTracker:
    def __init__(self, model_path=MODEL_PATH):
        if not model_path.is_file():
            raise FileNotFoundError(f"Missing {model_path}. Run python download_model.py.")
        options = vision.GestureRecognizerOptions(
            base_options=python.BaseOptions(model_asset_path=str(model_path)),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=1,
            min_hand_detection_confidence=0.6,
            min_hand_presence_confidence=0.6,
            min_tracking_confidence=0.6,
        )
        self.detector = vision.GestureRecognizer.create_from_options(options)
        self.last_timestamp = -1

    def detect(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp = max(time.monotonic_ns() // 1_000_000, self.last_timestamp + 1)
        self.last_timestamp = timestamp
        result = self.detector.recognize_for_video(image, timestamp)
        if not result.hand_landmarks:
            return None
        points = [(p.x, p.y, p.z) for p in result.hand_landmarks[0]]
        # Use 3D hand-relative geometry for gesture recognition; image coordinates for motion.
        geometry = ([(p.x, p.y, p.z) for p in result.hand_world_landmarks[0]]
                    if result.hand_world_landmarks else [])
        side = result.handedness[0][0].category_name if result.handedness else "Unknown"
        categories = result.gestures[0] if result.gestures and result.gestures[0] else []
        top = max(categories, key=lambda c: c.score) if categories else None
        return Hand(points, geometry, side,
                    top.category_name if top else "None",
                    float(top.score) if top else 0.0)

    def close(self):
        self.detector.close()
