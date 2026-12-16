"""Четыре способа упорядочить список на месте."""
from calc.arrays import MIN_VALUE, MAX_VALUE

def wrong_order(a, b, descending):
    """Нужно ли поменять порядок двух чисел?"""
    if descending:
        return a < b
    return a > b

def bubble(values, descending=False):
    """Сравнивать соседей, пока есть обмены."""
    for end in range(len(values) - 1, 0, -1):
        changed = False
        # За проход ставим одно число на место end.
        for j in range(end):
            if wrong_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                changed = True
        if not changed:
            break

def selection(values, descending=False):
    """Выбирать минимум или максимум оставшейся части."""
    for i in range(len(values) - 1):
        best = i
        for j in range(i + 1, len(values)):
            if wrong_order(values[best], values[j], descending):
                best = j
        # Переносим выбранное число на позицию i.
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    """Вставлять очередное число в упорядоченную часть."""
    for i in range(1, len(values)):
        current = values[i]
        j = i
        # Сдвигаем соседей вправо, освобождая место.
        while j > 0 and wrong_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1
        values[j] = current

METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
}
