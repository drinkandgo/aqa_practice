"""
6. Подсчёт слов через split и strip
Напишите функцию count_words(text), которая принимает строку, убирает пробелы в начале и в конце (strip),
разбивает её на слова (split) и возвращает количество слов.
"""

def count_words(text: str) -> int:
    return len(text.strip().split(" "))

# print(count_words("  Hello, world! This is Python.  "))  # 5
