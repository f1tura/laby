# Блок А, задача 4. Сумма цифр без строк и списков.
def digit_sum(number):
    if number < 10:
        return number
    return number % 10 + digit_sum(number // 10)


# Блок Б, задача 1. Рекурсивное чтение до нуля без параметров.
def maximum():
    number = int(input())
    if number == 0:
        return 0
    return max(number, maximum())


if __name__ == "__main__":
    block = input("Блок (А или Б): ").strip().lower()
    if block in ("а", "a"):
        print(digit_sum(abs(int(input("Число: ")))))
    elif block in ("б", "b"):
        print("Введите натуральные числа по одному в строке. Последним введите 0.")
        print(maximum())
    else:
        print("Выберите блок А или Б.")

