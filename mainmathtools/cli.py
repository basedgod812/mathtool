import argparse
from calc import series, integrate, arrays, sorting

def build_parser(): #что пользователь может написать в терминале
    """Описать команды приложения и их параметры"""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description = "Вычисления и обработка массивов"
    )
    command = parser.add_subparsers(dest="command")#создает место для команд

    solve = command.add_parser("solve", help="Rешить уравнение")
    solve.add_argument("-a", type=int, help="коэффициент A")
    solve.add_argument("-b", type=int, help="коэффициент B")
    solve.add_argument("-c", type=int, help="коэффициент C")

    stats = command.add_parser("stats", help="Посчитать статистику", allow_abbrev=False)#команта статс
    stats.add_argument("--input", help="Файл с числами")#можно указать файл с числами

    series_command = command.add_parser(
        "series", help="Найти сумму ряда", allow_abbrev=False
    )
    series_command.add_argument(
        "--func", required=True, choices=sorted(series.FORMULAS), help="Название ряда"
    )
    stop = series_command.add_mutually_exclusive_group(required=True)
    stop.add_argument("--terms", type=int, help="Количество слагаемых")
    stop.add_argument("--eps", type=float, help="Точность суммирования")

    integral = command.add_parser(
        "integrate", help="Вычислить интеграл", allow_abbrev=False
    )
    integral.add_argument(
        "--func", required=True, choices=sorted(integrate.FUNCTIONS),
        help="Имя функции"
    )
    integral.add_argument(
        "--from", dest="lower", required=True, type=float, help="Начало промежутка"
    )
    integral.add_argument(
        "--to", dest="upper", required=True, type=float, help="Конец промежутка"
    )
    integral.add_argument(
        "--steps", required=True, type=int, help="Число прямоугольников"
    )

    fill = command.add_parser("fill", help="Создать массив", allow_abbrev=False)
    fill.add_argument("-c", "--count", type=int, required=True, help="Количество чисел")
    fill.add_argument("--min", type=int, default=arrays.MIN_VALUE, help="Нижняя граница")
    fill.add_argument("--max", type=int, default=arrays.MAX_VALUE, help="Верхняя граница")
    fill.add_argument("--seed", type=int, help="Начальное значение генератора")
    fill.add_argument("-o", "--output", help="Файл результата")

    sort = command.add_parser("sort", help="Отсортировать массив", allow_abbrev=False)
    sort.add_argument("-m", "--method", required=True, choices=sorting.METHODS)
    sort.add_argument("--order", choices=["asc", "desc"], default="asc")
    sort.add_argument("-i", "--input", help="Исходный файл")
    sort.add_argument("-o", "--output", help="Файл результата")

    search = command.add_parser("search", help="Двоичный поиск", allow_abbrev=False)
    search.add_argument("-v", "--value", type=int, required=True, help="Искомое число")
    search.add_argument("-i", "--input", help="Файл с числами по возрастанию")
    return parser
