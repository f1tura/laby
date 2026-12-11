from math import prod


def read_list(prompt):
    values = list(map(float, input(prompt).replace(",", ".").split()))
    if not values:
        raise ValueError("Введите хотя бы одно число.")
    return values


def replace_zeros(values):
    average = sum(values) / len(values)
    return [average if value == 0 else value for value in values]


if __name__ == "__main__":
    values = read_list("Задание 1. Введите числа через пробел: ")
    print(f"Сумма: {sum(values):g}")
    print(f"Произведение: {prod(values):g}")

    values = read_list("Задание 2. Введите вещественные числа через пробел: ")
    print("После замены:", *(f"{value:g}" for value in replace_zeros(values)))

