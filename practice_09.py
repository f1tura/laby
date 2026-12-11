from pathlib import Path

from practice_08 import divide_row, format_matrix, parse_row, transpose


def run(source, destination):
    lines = source.read_text(encoding="utf-8-sig").strip().splitlines()
    if not lines:
        raise ValueError("Входной файл пуст.")
    n, k = map(int, lines[0].split())
    if n < 1 or len(lines) != n + 1:
        raise ValueError("В первой строке укажите n и k, затем запишите n строк матрицы.")
    matrix = [parse_row(line, n) for line in lines[1:]]
    try:
        divided = format_matrix(divide_row(matrix, k))
    except ValueError as error:
        divided = str(error)
    transposed = format_matrix(transpose(matrix))
    result = f"Задание 1. Деление строки\n{divided}\n\nЗадание 2. Транспонирование\n{transposed}\n"
    destination.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    prefix = input("Введите ФИО и группу в формате ФИО_группа (Enter — пример): ").strip()
    prefix = prefix or "ФИО_группа"
    target = folder / f"{prefix}_vivod.txt"
    try:
        run(folder / f"{prefix}_vvod.txt", target)
        print(f"Результат сохранён в {target.name}")
    except (OSError, ValueError) as error:
        print(error)

