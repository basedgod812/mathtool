#читаем числа и считаем статистику по ним
import math

MAX_COUNT = 20
MAX_ABS = 10000

def parse_numbers(lines): #читает строки 
    """Прочитать числа и проверить, подходят ли они."""
    numbers = []
    #читаем строки по очереди и проверяем каждое число
    for line in lines: #берем строки по очереди
        #разбиваем строку на отдельные числа по пробелам
        for word in line.split():
            try:
                value = float(word)
            except ValueError:
                raise ValueError(f"{word} не является числом") from None

            if not math.isfinite(value):#проверяет что число конечное
                raise ValueError("число должно быть конечным")

            #проверяем число по модулю
            if abs(value) > MAX_ABS:
                raise ValueError("число вне диапазона от -10000 до 10000")

            #проверяем не набрали ли уже 20 чисел
            if len(numbers) == MAX_COUNT:
                raise ValueError("можно ввести не больше 20 чисел")

            numbers.append(value)

    #проверяем не остался ли список пустым
    if not numbers:
        raise ValueError("список чисел пуст")

    return numbers

def total(numbers):
    """Найти сумму чисел."""
    result = 0.0

    for number in numbers:
        result += number

    return result

def mean(numbers):
    """Найти среднее арифметическое."""
    return total(numbers) / len(numbers) #sum/kolvo

def minimum(numbers):
    """Найти наименьшее число."""
    return min(numbers)

def maximum(numbers):
    """Найти наибольшее число."""
    return max(numbers)

def positives(numbers):
    """Посчитать положительные числа."""
    count = 0
    for number in numbers:
        if number > 0:
            count += 1
    return count

def negatives(numbers):
    """Посчитать отрицательные числа."""
    count = 0
    for number in numbers:
        if number < 0:
            count += 1
    return count

def sum_squares(numbers):
    """Найти сумму квадратов чисел."""
    result = 0.0
    for number in numbers:
        #возводим каждое число в квадрат и прибавляем к сумме
        result += number ** 2
    return result

def rms(numbers):
    """Найти среднее квадратическое."""
    return math.sqrt(sum_squares(numbers) / len(numbers))

def squared_deviations(numbers):
    """Найти сумму квадратов отклонений от среднего."""
    average = mean(numbers)
    result = 0.0
    #из каждого числа вычитаем среднее и складываем квадраты разностей
    for number in numbers:
        result += (number - average) ** 2
    return result

def variance(numbers):
    """Найти дисперсию."""
    return squared_deviations(numbers) / len(numbers)

def deviation(numbers):
    """Найти среднеквадратическое отклонение."""
    return math.sqrt(variance(numbers))

def sample_deviation(numbers):
    """Найти выборочное стандартное отклонение."""
    #для одного числа пришлось бы делить на ноль
    if len(numbers) == 1:
        return None

    return math.sqrt(squared_deviations(numbers) / (len(numbers) - 1))

#для каждого показателя указываем название, функцию и формат вывода
INDICATORS = (
    ("Количество", len, "d"),
    ("Сумма", total, ".3f"),
    ("Ср. арифм.", mean, ".3f"),
    ("Сумма кв.", sum_squares, ".3f"),
    ("Ср. кв.", rms, ".3f"),
    ("Дисперсия", variance, ".3f"),
    ("СКО", deviation, ".3f"),
    ("Станд. откл.", sample_deviation, ".3f"),
    ("Наименьшее", minimum, ".3f"),
    ("Наибольшее", maximum, ".3f"),
    ("Положительных", positives, "d"),
    ("Отрицательных", negatives, "d"),
)