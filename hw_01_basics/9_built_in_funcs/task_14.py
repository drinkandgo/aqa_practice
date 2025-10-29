"""
14. Сортировка ключей и значений словаря через sorted
Напишите две функции:
1. `sorted_dict_keys(d)` — возвращает список ключей `d` в отсортированном порядке.
2. `sorted_dict_items_by_value(d)` — возвращает список кортежей `(key, value)`, отсортированных по значению, используя `sorted`.
"""

def sorted_dict_keys(d: dict) -> list:
    return sorted(d.keys())

def sorted_dict_items_by_value(d: dict) -> list:
    return sorted(d.items(), key=lambda kv: kv[1])

# d = {'b': 2, 'a': 1, 'c': 3}
# print(sorted_dict_keys(d))            # ['a', 'b', 'c']
# print(sorted_dict_items_by_value(d))  # [('a', 1), ('b', 2), ('c', 3)]