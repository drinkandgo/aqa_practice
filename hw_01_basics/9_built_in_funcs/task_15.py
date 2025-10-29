"""
15. Комбинированное задание: map + filter + sorted
Напишите функцию `process_numbers(nums)`, которая:

1. С помощью `filter` и `lambda` отбирает чётные числа.
2. С помощью `map` и `lambda` возводит их в квадрат.
3. Возвращает готовый список, отсортированный по убыванию, с помощью `sorted(..., reverse=True)`.
"""

def process_numbers(nums: list) -> list:
    even_numbers = filter(lambda x: x % 2 == 0, nums)
    quadro_nums = list(map(lambda item: item ** 2, even_numbers))
    result = sorted(quadro_nums, reverse=True)
    return result

# print(process_numbers([5, 2, 7, 4, 1, 8]))  # [64, 16, 4]