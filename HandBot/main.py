import argparse
import time
from contextlib import ExitStack
from src.vision.gesture import classify, GestureDebouncer
from src.control.controller import Controller


def simulation(gui=True):
    from src.simulation.environment import Environment
    from src.simulation.robot_arm import RobotArm
    env = Environment(gui=gui)
    try:
        arm = RobotArm(env.client)
    except Exception:
        env.close()
        raise
    return env, arm


def sim_demo():
    env, arm = simulation()
    try:
        for position, gripper in [((0.45, 0, 0.45), 0.04),
                                  ((0.45, -0.25, 0.35), 0.0),
                                  ((0.45, 0.25, 0.55), 0.04)]:
            arm.move(position, gripper)
            for _ in range(360):
                env.step(1)
                time.sleep(1/240)
    finally:
        env.close()


def run(vision_only, camera_index):
    import cv2
    from src.vision.camera import Camera
    from src.vision.hand_tracker import HandTracker
    from src.ui.display import show
    with ExitStack() as stack:
        stack.callback(cv2.destroyAllWindows)
        tracker = HandTracker()
        stack.callback(tracker.close)
        camera = Camera(camera_index)
        stack.callback(camera.close)
        if not vision_only:
            env, arm = simulation()
            stack.callback(env.close)
        debounce = GestureDebouncer()
        controller = Controller()
        previous = time.monotonic()
        while True:
            frame = camera.read()
            if frame is None:
                print("Camera frame unavailable; ending session.")
                break
            hand = tracker.detect(frame)
            raw = classify(hand.image_points, hand.model_label, hand.model_score) if hand else classify(None)
            stable = debounce.update(raw)
            command = controller.update(hand.image_points if hand else None, stable)
            if not vision_only:
                arm.move(command.position, command.gripper)
                env.step()
            now = time.monotonic()
            fps = 1 / max(now - previous, 1e-6)
            previous = now
            if show(frame, hand, raw, stable, fps) in (ord("q"), 27):
                break


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SUNGEM HandBot")
    parser.add_argument("--mode", choices=["vision", "sim", "full"], default="full")
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()
    try:
        if args.mode == "sim":
            sim_demo()
        else:
            run(args.mode == "vision", args.camera)
    except KeyboardInterrupt:
        pass
