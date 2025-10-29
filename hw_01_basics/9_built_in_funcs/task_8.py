"""
8. Объединение слов в предложение через join
Напишите функцию make_sentence(words), которая принимает список слов
и собирает из них строку-предложение через пробел, используя join
"""

def make_sentence(words: list) -> str:
    return " ".join(words)

# print(make_sentence(["Python", "is", "fun"]))  # "Python is fun"
