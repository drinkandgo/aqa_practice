"""
3. Сортировка слов через sorted и list.sort
Напишите функцию, которая принимает список строк и возвращает его, отсортированный в алфавитном порядке. Реализуйте **два варианта**:

1. С помощью встроенной функции `sorted` — написать функцию `sort_words_by_sorted_method(words)`
2. С помощью метода списка `.sort()` (не возвращает новый список, а меняет существующий) — написать функцию `sort_words_by_sort_method(words)`
"""

def sort_words_by_sorted_method(words: list) -> list:
    return sorted(words)

def sort_words_by_sort_method(words: list) -> list:
    words.sort()
    return words

# print(sort_words_by_sorted_method(["banana", "apple", "cherry"]))
# print(sort_words_by_sort_method(["banana", "apple", "cherry"]))