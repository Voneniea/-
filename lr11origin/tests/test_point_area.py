import pytest
import math
from point_area import PointArea
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def area_checker():
    return PointArea(R=1.0)

def test_equivalence_classes(area_checker):
    # Класс 1: Закрашенная внутри (строгая IV четверть)
    assert area_checker.test_point(0.5, -0.5) == 1

    # Класс 2: Незакрашенная внутри
    assert area_checker.test_point(0.5, 0.5) == 2
    assert area_checker.test_point(-0.5, 0.5) == 2
    assert area_checker.test_point(-0.5, -0.5) == 2

    # Класс 3: Вне круга
    assert area_checker.test_point(2, 2) == 3

def test_boundary_values(area_checker):
    # Граница круга
    assert area_checker.test_point(1, 0) == 2
    assert area_checker.test_point(math.cos(-math.pi/4), math.sin(-math.pi/4)) == 1

    # Границы осей (должны быть в незакрашенной)
    assert area_checker.test_point(0.5, 0) == 2
    assert area_checker.test_point(0, -0.5) == 2
    assert area_checker.test_point(0, 0) == 2

    # Близко к границам
    assert area_checker.test_point(0.0001, -0.0001) == 1
    assert area_checker.test_point(1.0001, 0) == 3

def test_invalid_inputs(area_checker):
    with pytest.raises(TypeError):
        area_checker.test_point("a", 1)
    with pytest.raises(TypeError):
        area_checker.test_point(1, None)


с