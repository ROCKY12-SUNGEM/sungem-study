from config.settings import (
    CAMERA_X_RANGE, CAMERA_Y_RANGE, HOME_POSITION, WORKSPACE_Y, WORKSPACE_Z
)


def remap(value, source, target):
    ratio = (value - source[0]) / (source[1] - source[0])
    ratio = min(1.0, max(0.0, ratio))
    return target[0] + ratio * (target[1] - target[0])


def map_hand(points):
    # Palm center (wrist + four finger bases) is steadier than fingertips.
    indices = (0, 5, 9, 13, 17)
    x, y = [sum(points[i][axis] for i in indices) / len(indices)
            for axis in (0, 1)]
    return (HOME_POSITION[0],
            remap(x, CAMERA_X_RANGE, WORKSPACE_Y[::-1]),
            remap(y, CAMERA_Y_RANGE, WORKSPACE_Z[::-1]))
