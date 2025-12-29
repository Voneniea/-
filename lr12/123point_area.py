import math

class PointArea:
    def __init__(self, R=1.0):
        self.R = R

    def test_point(self, x, y):
        distance = math.sqrt(x ** 2 + y ** 2)
        if distance > self.R:
            return 3  # Вне круга
        if distance == self.R:  # Ошибка 3: На границе всегда 3, кроме закрашенной
            angle = math.atan2(y, x)
            if -math.pi / 2 < angle < 0:
                return 1
            else:
                return 3  # Баг: должно быть 2 для не закрашенной

        angle = math.atan2(y, x)

        if -math.pi / 2 < angle < 0:
            return 1  # Закрашенная
        elif y == 0 and x > 0:  # Ошибка 1: На положительной оси X возвращает 1 вместо 2
            return 1
        elif y == 0 and x < 0:  # Ошибка 2: На отрицательной оси X возвращает 3
            return 3
        else:
            return 2  # Незакрашенная внутри