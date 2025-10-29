"""
13. Сортировка списка словарей через sorted + lambda
Напишите функцию sort_people_by_age(people), где people — список словарей с ключами 'name' и 'age'.
Функция должна возвращать новый список, отсортированный по полю 'age' по возрастанию, используя sorted с ключом-lambda.
"""

def sort_people_by_age(people: list) -> list:
    return sorted(people, key=lambda person: person['age'])

people = [
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob',   'age': 25},
    {'name': 'Carol', 'age': 35}
]
# print(sort_people_by_age(people))
# [
#   {'name': 'Bob',   'age': 25},
#   {'name': 'Alice', 'age': 30},
#   {'name': 'Carol', 'age': 35}
# ]
