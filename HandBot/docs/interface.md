# Module interfaces
- Camera.read(): mirrored BGR frame (OpenCV) or None.
- HandTracker.detect(frame): Hand or None. image_points: 21 normalized (x,y,z) tuples (screen); geometry_points: 21 world landmark (x,y,z) tuples in metres relative to hand. handedness: string; model_label: pretrained label; model_score: classification score.
- classify(image_points, model_label, model_score): Gesture enum. No hand -> NO_HAND.
- Controller.update(image_points, gesture): RobotCommand(position: XYZ metres, gripper: per-finger displacement in metres).
- RobotArm.move(position, gripper): sets motor position targets; Environment.step() advances physics.
- Screen horizontal movement is mapped to negative robot Y (camera view dependent); screen vertical maps to negative robot Z. Robot X fixed at 0.45 m. No depth inference.
