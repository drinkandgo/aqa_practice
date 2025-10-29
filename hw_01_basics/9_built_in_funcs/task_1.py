"""
1. Квадраты через map
Напишите функцию squares_map(nums), которая принимает список чисел и возвращает новый список их квадратов, используя map.
"""

def squares_map(nums: list) -> list:
    return list(map(lambda x: x**2, nums))

#print(squares_map([1, 2, 3, 4]))  # [1, 4, 9, 16]
