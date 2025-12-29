import logging

logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')


def compute_sequence_sum(n_terms, p=1, q=1):
    if n_terms < 2:
        return 0
    x_prev2 = 0  # x0
    x_prev1 = 1  # x1
    total_sum = x_prev2 + x_prev1
    logging.info(f"Начало: x0={x_prev2}, x1={x_prev1}, sum={total_sum}")

    for i in range(2, n_terms + 1):
        x_current = p * x_prev1 + q * x_prev2
        try:
            assert total_sum + x_current < (1 << 63), f"Переполнение на шаге {i}: sum={total_sum + x_current}"
        except AssertionError as e:
            logging.error(e)
            break

        total_sum += x_current
        logging.info(f"Шаг {i}: x_current={x_current}, sum={total_sum}")

        x_prev2 = x_prev1
        x_prev1 = x_current

    return total_sum


# Параметры
n_terms = 155
result = compute_sequence_sum(n_terms)
print(f"Сумма последовательности: {result}")