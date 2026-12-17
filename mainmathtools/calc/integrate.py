#вычисляем интеграл методом левых прямоугольников
import math

MAX_STEPS = 100000

def ratio(x):
    """вычислить x / (x + 1)."""
    return x / (x + 1)

def root(x):
    """вычислить квадратный корень из x² + 1."""
    return math.sqrt(x * x + 1)


#для каждой функции указываем формулу, границы и можно ли брать края
FUNCTIONS = {
    "ratio": (ratio, "F(x) = x / (x + 1)", 0, 20, True),
    "root": (root, "F(x) = sqrt(x^2 + 1)", -5, 5, False),
}

def validate(a, b, steps, lower, upper, closed):#проверяет, что пределы конечные
    """проверить границы и количество шагов."""
    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("предел должен быть конечным числом")

    #начало отрезка должно быть меньше конца
    if a >= b:
        raise ValueError("начальный предел не меньше конечного")

    #если closed равен False, сами границы брать нельзя
    if a < lower or b > upper or (not closed and (a == lower or b == upper)):
        raise ValueError("предел вне промежутка")

    #проверяем количество прямоугольников
    if not 1 <= steps <= MAX_STEPS:
        raise ValueError("количество шагов вне диапазона")

def integrate(function, a, b, steps): #делит отрезок на равные части
    """сложить площади прямоугольников по значениям на левом краю."""
    #находим ширину одного прямоугольника
    dx = (b - a) / steps
    result = 0.0

    for i in range(steps):
        #берем левый край очередного прямоугольника
        x = a + i * dx
        #умножаем высоту на ширину и прибавляем площадь к сумме
        result += function(x) * dx

    return result