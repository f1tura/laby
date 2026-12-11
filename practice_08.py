def parse_row(line, n):
    row = list(map(float, line.replace(",", ".").split()))
    if len(row) != n:
        raise ValueError(f"В каждой строке матрицы должно быть {n} чисел.")
    return row


def divide_row(matrix, k):
    if not 1 <= k <= len(matrix):
        raise ValueError("Номер строки k должен быть от 1 до n.")
    index = k - 1
    divisor = matrix[index][index]
    if divisor == 0:
        raise ValueError("Диагональный элемент равен нулю.")
    result = [row.copy() for row in matrix]
    result[index] = [value / divisor for value in matrix[index]]
    return result


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def format_matrix(matrix):
    return "\n".join(" ".join(f"{value:.12g}" for value in row) for row in matrix)


def main():
    n = int(input("Порядок квадратной матрицы n: "))
    if n < 1:
        raise ValueError("Порядок матрицы должен быть положительным.")
    print(f"Введите {n} строк матрицы, числа через пробел.")
    matrix = [parse_row(input(), n) for _ in range(n)]
    k = int(input("Номер строки k (считая с 1): "))
    try:
        print("Задание 1. Результат деления строки")
        print(format_matrix(divide_row(matrix, k)))
    except ValueError as error:
        print(error)

    print("Задание 2. Транспонированная матрица")
    print(format_matrix(transpose(matrix)))


if __name__ == "__main__":
    main()

