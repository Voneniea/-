import math
import logging

logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')

def f(x, a, b):
    assert a <= x <= b, f"x={x} вышел за пределы [{a}, {b}]"
    return math.atan(0.7 * x) / (x + 1.48)

def trapezoid_integral(a, b, N):
    h = (b - a) / N
    integral = 0.5 * h * (f(a, a, b) + f(b, a, b))  # Края
    for k in range(1, N):
        x_k = a + k * h
        integral += h * f(x_k, a, b)
    return integral

def compute_integral(a, b, eps, FN, LN):
    N = 1
    step = 1
    while True:
        I_n = trapezoid_integral(a, b, N)
        I_2n = trapezoid_integral(a, b, 2 * N)
        delta = abs(I_2n - I_n) / 3

        logging.info(f"Шаг {step}: N={N}, I_n={I_n:.6f}, I_2n={I_2n:.6f}, delta={delta:.6f}")

        if step == FN:
            logging.debug(f"Значение интеграла на {FN}-ом шаге: {I_2n:.6f}")
        if step == LN:
            logging.info(f"Значение интеграла на {LN}-ом шаге: {I_2n:.6f}")

        if delta <= eps:
            logging.info(f"Достигнута точность eps={eps}. Финальный интеграл: {I_2n:.6f}")
            return I_2n
        N *= 2
        step += 1

# Параметры
a = 0.2
b = 0.5
eps = 0.0001
FN = 1  # А=1
LN = 6  # Е=6

result = compute_integral(a, b, eps, FN, LN)
print(f"Результат интеграла: {result:.6f}")