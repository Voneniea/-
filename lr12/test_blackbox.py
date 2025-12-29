import pytest
from point_area import (PointArea)

@pytest.fixture
def area_checker():
    return PointArea(R=1.0)

def test_inside_shaded(area_checker):  # Закрашенная (IV четверть внутри)
    assert area_checker.test_point(0.5, -0.5) == 1

def test_inside_unshaded(area_checker):  # Незакрашенная внутри (другие четверти)
    assert area_checker.test_point(0.5, 0.5) == 2  # I
    assert area_checker.test_point(-0.5, 0.5) == 2  # II
    assert area_checker.test_point(-0.5, -0.5) == 2  # III

def test_outside(area_checker):  # Вне круга
    assert area_checker.test_point(2.0, 2.0) == 3
    assert area_checker.test_point(-2.0, -2.0) == 3

def test_boundaries(area_checker):  # Границы
    assert area_checker.test_point(1.0, 0.0) == 2  # На оси X положительной (граница)
    assert area_checker.test_point(0.0, -1.0) == 2  # На оси Y отрицательной (граница, но в закрашенной? Нет, оси в 2 по коду)
    assert area_checker.test_point(math.cos(-math.pi/4), math.sin(-math.pi/4)) == 1  # На границе сектора
    assert area_checker.test_point(0.0, 0.0) == 2  # Origin
    assert area_checker.test_point(-1.0, 0.0) == 2  # Ось X отрицательная

def test_near_boundaries(area_checker):  # Близко к границам
    assert area_checker.test_point(0.999, 0.0) == 2  # Внутри на оси X
    assert area_checker.test_point(1.001, 0.0) == 3  # Снаружи на оси X
    assert area_checker.test_point(0.0001, -0.0001) == 1  # Близко к origin в IV
    assert area_checker.test_point(0.5, -0.0001) == 1  # Близко к оси X в IV

def test_invalid_inputs(area_checker):  # Ошибочные входы
    with pytest.raises(TypeError):
        area_checker.test_point("a", 1.0)
    with pytest.raises(TypeError):
        area_checker.test_point(1.0, None)
    with pytest.raises(TypeError):
        area_checker.test_point([1], 1.0)

# Добавь больше: тесты на большие/маленькие числа, NaN, inf
def test_extreme_values(area_checker):
    import math
    assert area_checker.test_point(math.inf, 0) == 3
    assert area_checker.test_point(math.nan, 0) == 3  # Ожидаем 3 или exception

# И т.д. — цель 15-20 тестов для покрытия