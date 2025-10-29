"""
7. Нормализация пробелов через split + join
Напишите функцию normalize_whitespace(text), которая удаляет лишние пробелы между словами,
приводя все последовательности пробелов к одному, используя split и join.
"""

def normalize_whitespace(text: str) -> str:
    words = text.split()
    return " ".join(words)

# print(normalize_whitespace("This   is   a    test"))  # "This is a test"
