#считаем сумму ряда по количеству слагаемых или по точности
import math

MAX_TERMS = 10000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100000
#определяем сколько знаков после запятой выводить
DIGITS = math.ceil(-math.log10(MAX_EPS))
#чередуем знаки слагаемых плюс для нечётных номеров, минус для чётных.
def sign(n):
    """вернуть знак слагаемого с номером n."""
    return -1 if n % 2 == 0 else 1

def third(n):
    """вычислить слагаемое ряда third."""
    return sign(n) / (3 * n)

def sqplus(n):
    """вычислить слагаемое ряда sqplus."""
    return sign(n) / (n * n + 1)


#для каждого ряда указываем функцию и текст формулы
FORMULAS = {
    "third": (third, "S = 1/3 - 1/6 + 1/9 - ..."),
    "sqplus": (sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
}

def sum_by_count(term, count): #складывает слагаемые с первого до указанного номера
    """сложить заданное число слагаемых."""
    #проверяем количество слагаемых
    if not 1 <= count <= MAX_TERMS:
        raise ValueError("количество слагаемых вне диапазона")
    
    result = 0.0
    #добавляем 1 к count, чтобы учесть последнее слагаемое
    for n in range(1, count + 1):
        result += term(n)

    return result, count

def sum_by_eps(term, eps):#добавляет  слагаемое, потом проверяет его модуль
    """сложить ряд до первого достаточно малого слагаемого."""
    #проверяем заданную точность
    if not 0 < eps <= MAX_EPS:
        raise ValueError("точность вне диапазона")

    result = 0.0
    #ограничиваем число повторений, чтобы цикл не шел бесконечно
    for n in range(1, MAX_ITERATIONS + 1):
        value = term(n)
        result += value

        #если модуль слагаемого меньше eps, возвращаем сумму и номер слагаемого
        if abs(value) < eps:
            return result, n

    raise ValueError("точность не достигнута")