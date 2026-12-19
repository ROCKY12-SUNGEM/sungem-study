from config.settings import SMOOTHING


class EMA:
    def __init__(self, initial, alpha=SMOOTHING):
        self.value = tuple(initial)
        self.alpha = alpha

    def update(self, target):
        self.value = tuple(old + self.alpha * (new - old)
                           for old, new in zip(self.value, target))
        return self.value
