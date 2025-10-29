"""
9. Расширение списка через extend и альтернативный вариант
Напишите функцию, которая объединяет два списка. Реализуйте **два варианта**:

1. С помощью метода `extend` — функция `merge_lists_by_extend(a, b)` ;
2. Через оператор `+`, без использования `extend` — функция `merge_lists_without_extend(a, b)` .
"""

def merge_lists_by_extend(a: list, b: list) -> list:
    a.extend(b)
    return a

def merge_lists_without_extend(a: list, b: list) -> list:
    return a + b

# print(merge_lists_by_extend([1, 2], [3, 4]))  # [1, 2, 3, 4]
# print(merge_lists_without_extend([1, 2], [3, 4]))  # [1, 2, 3, 4]