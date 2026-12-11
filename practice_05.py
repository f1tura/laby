import re


def count_words(text):
    return len(re.findall(r"[^\W\d_]+(?:[-‑’'][^\W\d_]+)*", text))


if __name__ == "__main__":
    sentence = input("Введите строку, заканчивающуюся точкой: ")
    print("Количество слов:", count_words(sentence))

