"""
11. Трансформация значений словаря через map + lambda
Напишите функцию double_dict_values(d), которая принимает словарь d с числовыми значениями
и возвращает новый словарь, в котором каждое значение умножено на 2. Используйте map вместе с lambda.
"""

def double_dict_values(d: dict) -> dict:
    doubled_items = map(lambda kv: (kv[0], kv[1] * 2), d.items())
    return dict(doubled_items)

# print(double_dict_values({'a': 1, 'b': 2, 'c': 3}))
# {'a': 2, 'b': 4, 'c': 6}
