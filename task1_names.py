def sum_positive(numbers):
    """Функция суммы положительных чисел"""
    total = 0
    for n in numbers:
        if n > 0:
            total = total + n
    return total

# Пример использования: 
# Code: sum_positive([2, 7, -1, 0, 9])
# Output: 18