from functools import reduce
"""
5. Накопление результата через functools.reduce
Напишите функцию product(nums), которая возвращает произведение всех чисел в списке, используя functools.reduce.
"""

def product(nums: list) -> int:
    return reduce(lambda x, y: x * y, nums)

# print(product([1, 2, 3, 4]))  # 24