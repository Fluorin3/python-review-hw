def sum_positive(numbers):
    """Функция суммы положительных чисел"""
    total = 0
    for n in numbers:
        if n > 0:
            total = total + n
    return total