"""Генерация, проверка и поиск чисел."""
import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

def check_count(count):
    """Проверить размер массива."""
    if count < 1 or count > MAX_COUNT:
        raise ValueError(f"количество элементов вне диапазона 1..{MAX_COUNT}")

def parse_array(text):
    """Преобразовать текст в список и проверить числа."""
    words = text.replace(",", " ").split()
    check_count(len(words))
    values = []
    for word in words:
        try:
            number = int(word)
        except ValueError:
            raise ValueError("ожидались целые числа")
        if number < MIN_VALUE or number > MAX_VALUE:
            raise ValueError(f"элемент вне диапазона {MIN_VALUE}..{MAX_VALUE}")
        values.append(number)
    return values

def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создать список случайных целых чисел, включая обе границы."""
    check_count(count)
    if low < MIN_VALUE or high > MAX_VALUE or low > high:
        raise ValueError(f"нужны границы {MIN_VALUE} <= min <= max <= {MAX_VALUE}")
    random.seed(seed)
    values = []
    for i in range(count):
        values.append(random.randint(low, high))
    return values
