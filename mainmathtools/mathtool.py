#импорт библиотек
import sys
import time

from calc import equation, stats, series, integrate, arrays, sorting
from cli import build_parser

def handle_solve(args):
    """получить коэффициенты и показать решение."""
    a, b, c = args.a, args.b, args.c
    if a is None and b is None and c is None:
        try:
            a = int(input("Введите A: "))
            b = int(input("Введите B: "))
            c = int(input("Введите C: "))
        except (ValueError, EOFError):
            raise ValueError("error коэффициент не является целым числом") from None
    elif a is None or b is None or c is None:
        raise ValueError("укажите три коэффициента либо ниолдного")
    kind, d, korni = equation.solve(a, b, c)

    print(f"Уравнение {kind}")

    if d is not None:
        print(f"D = {d}")

    if len(korni) == 2:
        print(f"x1 = {korni[0]:.3f}")
        print(f"x2 = {korni[1]:.3f}")
    elif len(korni) == 1:
        print(f"x = {korni[0]:.3f}")
    else:
        print("корней нет")

def handle_stats(args):
    """прочитать числа из файла или с клавиатуры."""
    if args.input is None:
        numbers = stats.parse_numbers(sys.stdin)
    else:
        try:
            with open(args.input, encoding="utf-8-sig") as source:
                numbers = stats.parse_numbers(source)
        except OSError:
            raise ValueError("не удалось открыть файл с числами") from None

    for label, function, form in stats.INDICATORS:
        value = function(numbers)

        if value is None:
            text = "НЕ СУЩЕСТВУЕТ"
        else:
            text = format(value, form)

        print(f"{label}: {text}")

def handle_series(args):
    """рассчитать и вывести сумму выбранного ряда."""
    term, formula = series.FORMULAS[args.func]

    if args.terms is None:
        result, count = series.sum_by_eps(term, args.eps)
    else:
        result, count = series.sum_by_count(term, args.terms)

    print(formula)
    print(f"слагаемых: {count}")
    print(f"сумма ряда: {result:.{series.DIGITS}f}")

def handle_integrate(args):
    """проверить данные, вычислить интеграл и показать результат."""
    function, formula, lower, upper, closed = integrate.FUNCTIONS[args.func]

    integrate.validate(args.lower, args.upper, args.steps, lower, upper, closed)
    result = integrate.integrate(function, args.lower, args.upper, args.steps)

    print(formula)
    print(f"значение интеграла: {result:.4f}")

def read_array(path):
    """Прочитать числа из файла или до пустой строки с клавиатуры."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as file:
            return arrays.parse_array(file.read())

    print("Введите числа. Для завершения оставьте строку пустой.", file=sys.stderr)
    lines = []
    # Цикл сам заканчивается, когда ввод завершён (EOF).
    for line in sys.stdin:
        if line.strip() == "":
            break
        lines.append(line)
    return arrays.parse_array(" ".join(lines))

def write_array(values, path):
    """Напечатать числа через пробел на экране или в файле."""
    # Звёздочка передаёт числа по одному, без скобок списка.
    if path is None:
        print(*values)
    else:
        with open(path, "w", encoding="utf-8") as file:
            print(*values, file=file)
        print(f"Записано элементов: {len(values)} в файл {path}")

def measure(name, operation, parameters):
    """Измерить только расчёт, без чтения и записи."""
    start = time.perf_counter()
    # Для сортировки вызов operation(*parameters) означает operation(values, descending).
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result

def handle_fill(args):
    """Создать и вывести массив."""
    values = arrays.fill(args.count, args.min, args.max, args.seed)
    write_array(values, args.output)

def handle_sort(args):
    """Выбрать метод и направление сортировки."""
    values = read_array(args.input)
    descending = args.order == "desc"
    method = sorting.METHODS[args.method]
    measure(f"sort ({args.method})", method, [values, descending])
    write_array(values, args.output)
    print("Массив отсортирован.")

def handle_search(args):
    """Проверить порядок и показать позицию, начиная с единицы."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"модуль искомого числа больше {arrays.MAX_SEARCH}")
    values = read_array(args.input)
    arrays.check_order(values)
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f"Значение {args.value} не найдено.", file=sys.stderr)
        return 1
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")

HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}

def main():
    """Разобрать команду и вернуть код завершения."""
    parser = build_parser()
    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        return 0
    try:
        result = HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        if args.command in ("fill", "sort", "search"):
            print(f"ОШИБКА: {error}", file=sys.stderr)
        else:
            print(f"error: {error}", file=sys.stderr)
        return 1
    if result is None:
        return 0
    return result


if __name__ == "__main__":
    sys.exit(main())
