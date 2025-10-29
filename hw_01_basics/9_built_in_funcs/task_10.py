"""
10. Удаление элементов через pop
Напишите функцию pop_until_zero(nums), которая принимает список чисел
и последовательно извлекает (pop) элементы с конца до тех пор, пока не встретит 0,
и возвращает список извлечённых элементов (без самого нуля).
"""

def pop_until_zero(nums: list) -> list:
    popped_items = []
    for i in range(len(nums)):
        item = nums.pop()
        if item == 0:
            return popped_items
        popped_items.append(item)
    return popped_items

# print(pop_until_zero([5, 3, 1, 0, 7, 8]))  # [8, 7]