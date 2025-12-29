import math


class PointArea:
    def __init__(self, R=1.0):
        self.R = R

    def test_point(self, x, y):
        distance = math.sqrt(x ** 2 + y ** 2)
        if distance > self.R:
            return 3  # Вне круга

        angle = math.atan2(y, x)

        if -math.pi / 2 < angle < 0:
            return 1  # Закрашенная
        else:
            return 2  # Незакрашенная внутри (включая все оси и другие четверти)