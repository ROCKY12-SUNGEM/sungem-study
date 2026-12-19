# MVP architecture
Webcam -> MediaPipe Gesture Recognizer (landmarks + pretrained label) -> four-class label mapping -> debouncer -> coordinate mapping / EMA -> PyBullet inverse kinematics -> Panda joints.
The main process owns the GUI and advances the physics. A held gesture for 4 frames enables motion/reset. FIST / UNKNOWN / NO_HAND immediately holds the last commanded target (not a hardware emergency stop).
The physics demo uses a fixed-base Franka Panda robot from pybullet_data. No physical robot, depth sensing, ROS2, or networking.
