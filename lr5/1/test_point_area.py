import pytest
import math
from point_area import PointArea

#"Таблица" тестовых наборов (x, y, expected)
@pytest.mark.parametrize("x, y, expected", [
    (0.5, -0.5, 1),   # Закрашенная (IV внутри)
    (0.5, 0.5, 2),    # Незакрашенная (I внутри)
    (-0.5, 0.5, 2),   # II внутри
    (-0.5, -0.5, 2),  # III внутри
    (2, 2, 3),        # Вне

    (1, 0, 2),        # Граница X+, незакр.
    (math.cos(-math.pi/4), math.sin(-math.pi/4), 1),  # Граница IV, закр.
    (0.5, 0, 2),      # Ось X внутри, незакр.
    (0, -0.5, 2),     # Ось Y- внутри, незакр
    (0, 0, 2),        # Центр
    (0.0001, -0.0001, 1),  # Близко к осям, IV закр.
    (1.0001, 0, 3),   # Чуть вне
    (0, 1, 2),        # Ось Y+ внутри
    (-1, 0, 2),       # Ось X- внутри (angle=pi, незакр.)
    (math.cos(-math.pi/2 + 0.0001), math.sin(-math.pi/2 + 0.0001), 1),  # Близко к -pi/2 сверху, закр.
    (math.cos(0 - 0.0001), math.sin(0 - 0.0001), 1),  # Близко к 0 снизу, закр.
    (math.cos(-math.pi/2), math.sin(-math.pi/2), 2),  # Точно -pi/2, незакр.
    (math.cos(0), math.sin(0), 2),   # Точно 0, незакр.
    (math.sqrt(2)/2 + 0.0001, -math.sqrt(2)/2 + 0.0001, 3),  # Чуть вне IV
])
def test_point_area(x, y, expected):
    checker = PointArea(R=1.0)
    assert checker.test_point(x, y) == expected

# Invalid inputs отдельно (parametrize для ошибок)
@pytest.mark.parametrize("x, y", [
    ("a", 1),    # str
    (1, None),   # None
    (1, "b"),    # str
])
def test_invalid_inputs(x, y):
    checker = PointArea(R=1.0)
    with pytest.raises(TypeError):
        checker.test_point(x, y)