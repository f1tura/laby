from calendar import isleap, monthrange
from math import isqrt, sqrt


def numbers(count, convert=float):
    values = tuple(map(convert, input(f"Введите {count} чисел через пробел: ").split()))
    if len(values) != count:
        raise ValueError(f"Нужно ввести {count} чисел.")
    return values


def run(task):
    if task == 0:
        values = [value for value in numbers(3, int) if 1 <= value <= 3]
        print(*values) if values else print("Подходящих чисел нет.")
    elif task == 1:
        a, b = numbers(2)
        print(a if a >= b else b)
    elif task == 2:
        n = int(input("Число: "))
        print("Чётное" if n % 2 == 0 else "Нечётное")
    elif task == 3:
        digits = str(abs(int(input("Целое число: "))))
        print("Чётные:", *(d for d in digits if int(d) % 2 == 0))
        print("Нечётные:", *(d for d in digits if int(d) % 2 != 0))
    elif task == 4:
        n = int(input("Число: "))
        prime = n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))
        print("Простое" if prime else "Не простое")
    elif task == 5:
        print(sum(numbers(3)) / 3)
    elif task == 6:
        print("Кратно 7" if int(input("Число: ")) % 7 == 0 else "Не кратно 7")
    elif task == 7:
        print("Високосный" if isleap(int(input("Год: "))) else "Невисокосный")
    elif task == 8:
        month = int(input("Номер месяца: "))
        year = int(input("Год (Enter — невисокосный год): ") or "2025") if month == 2 else 2025
        print(monthrange(year, month)[1])
    elif task == 9:
        a, b, c = sorted(numbers(3))
        if a <= 0 or a + b <= c:
            print("Треугольник с такими сторонами не существует.")
        else:
            p = (a + b + c) / 2
            print(sqrt(p * (p - a) * (p - b) * (p - c)))
    elif task == 10:
        a, b, c = numbers(3)
        print("Равны" if a == b == c else "Не все равны")
    elif task == 11:
        age = int(input("Возраст: "))
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным.")
        print("Несовершеннолетний" if age < 18 else "Совершеннолетний")
    elif task == 12:
        n = float(input("Число: "))
        print("Положительное" if n > 0 else "Отрицательное" if n < 0 else "Ноль")
    elif task == 13:
        year = int(input("Год: "))
        print("Високосный" if isleap(year) else "Невисокосный")
        print("Дней в феврале:", monthrange(year, 2)[1])
    elif task == 14:
        x, y = numbers(2)
        print("Принадлежит" if 0 <= x <= 5 and 0 <= y <= 5 else "Не принадлежит")
    elif task == 15:
        a, b = numbers(2)
        print("Сумма:", a + b)
        print("Разность:", a - b)
    elif task == 16:
        n = int(input("Число: "))
        if n % 15 == 0:
            print("Кратно 3 и 5")
        elif n % 3 == 0:
            print("Кратно только 3")
        elif n % 5 == 0:
            print("Кратно только 5")
        else:
            print("Не кратно ни 3, ни 5")
    elif task == 17:
        print("Вековой" if int(input("Год: ")) % 100 == 0 else "Невековой")
    elif task == 18:
        print("Целое" if float(input("Число: ")).is_integer() else "Дробное")
    else:
        raise ValueError("Выберите номер от 0 до 18.")


if __name__ == "__main__":
    try:
        run(int(input("Номер задачи (0 — интервал [1, 3], 1–18 — остальные): ")))
    except ValueError as error:
        print(error)

