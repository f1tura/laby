def divisible_by_digits(number):
    remaining = number
    while remaining:
        remaining, digit = divmod(remaining, 10)
        if digit == 0 or number % digit:
            return False
    return True


def swap_ends(values):
    values[0], values[-1] = values[-1], values[0]


if __name__ == "__main__":
    n = int(input("Задание 1. Введите n: "))
    print("Числа, делящиеся на каждую свою цифру:")
    print(*(number for number in range(1, n + 1) if divisible_by_digits(number)))

    m = int(input("Задание 2. Введите длину массива m: "))
    values = list(map(float, input("Введите элементы массива через пробел: ").replace(",", ".").split()))
    if m < 1 or len(values) != m:
        raise ValueError("Длина массива должна быть положительной и совпадать с числом элементов.")
    print("Исходный массив:", *(f"{value:g}" for value in values))
    swap_ends(values)
    print("Полученный массив:", *(f"{value:g}" for value in values))

