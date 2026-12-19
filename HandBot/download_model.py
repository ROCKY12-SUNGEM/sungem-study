from urllib.request import urlretrieve
from config.settings import MODEL_PATH

URL = ("https://storage.googleapis.com/mediapipe-models/gesture_recognizer/"
       "gesture_recognizer/float16/1/gesture_recognizer.task")

if __name__ == "__main__":
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    temp = MODEL_PATH.with_suffix(".tmp")
    try:
        urlretrieve(URL, temp)
        temp.replace(MODEL_PATH)
        print(f"Saved: {MODEL_PATH}")
    finally:
        if temp.exists():
            temp.unlink()
