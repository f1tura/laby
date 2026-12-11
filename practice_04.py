def fibonacci_sum(count, start=1):
    first, second = 1, 1
    total = 0
    for position in range(1, start + count):
        if position >= start:
            total += first
        first, second = second, first + second
    return total


def run(task):
    if task in (1, 2, 3):
        a = int(input("A: "))
        b = int(input("B: "))
        if task == 1:
            print(*range(a, b + 1))
        elif task == 2:
            step = 1 if a <= b else -1
            print(*range(a, b + step, step))
        else:
            first = a if a % 2 else a - 1
            print(*range(first, b - 1, -2))
        return

    n = int(input("N: "))
    if n < 0:
        raise ValueError("N должно быть неотрицательным.")
    if task == 4:
        total = 0
        for _ in range(n):
            total += int(input())
        print(total)
    elif task == 5:
        total = 0
        for number in range(1, n + 1):
            total += number**3
        print(total)
    elif task in (6, 7):
        factorial, total = 1, 0
        for number in range(1, n + 1):
            factorial *= number
            total += factorial
        print(factorial if task == 6 else total)
    elif task == 8:
        if n > 9:
            raise ValueError("Для лесенки N должно быть не больше 9.")
        line = ""
        for number in range(1, n + 1):
            line += str(number)
            print(line)
    elif task == 9:
        print(fibonacci_sum(n))
    elif task == 10:
        k = int(input("K: "))
        if k < 1:
            raise ValueError("K должно быть положительным.")
        print(fibonacci_sum(n, k))


if __name__ == "__main__":
    try:
        task = int(input("Номер задачи (1–10): "))
        if task not in range(1, 11):
            raise ValueError("Выберите номер от 1 до 10.")
        run(task)
    except ValueError as error:
        print(error)

