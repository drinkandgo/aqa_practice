"""
2. Фильтрация чётных через filter
Напишите функцию filter_even(nums), которая принимает список чисел и возвращает список только чётных, используя filter.
"""

def filter_even(nums: list) -> list:
    return list(filter(lambda x: x % 2 == 0, nums))

#print(filter_even([1, 2, 3, 4, 5, 6]))  # [2, 4, 6]
