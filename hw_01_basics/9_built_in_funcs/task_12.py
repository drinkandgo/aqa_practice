"""
12. Фильтрация словаря через filter + lambda
Напишите функцию filter_dict_by_value(d, threshold), которая принимает словарь d и число threshold,
и возвращает новый словарь, содержащий только те пары, у которых значение больше threshold.
Используйте filter вместе с lambda, а затем соберите результат обратно в словарь.
"""

def filter_dict_by_value(d: dict, threshold: int) -> dict:
    kv_pairs = filter(lambda kv: kv[1] > threshold, d.items())
    return dict(kv_pairs)

# print(filter_dict_by_value({'x': 10, 'y': 3, 'z': 7}, 5))
# {'x': 10, 'z': 7}