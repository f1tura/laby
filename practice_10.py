import operator
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

AUTHOR = "ФИО автора"
OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}


def main():
    root = tk.Tk()
    root.title(AUTHOR)
    root.geometry("660x360")

    style = ttk.Style(root)
    style.configure("TNotebook.Tab", padding=(24, 8))
    tabs = ttk.Notebook(root)
    tabs.pack(fill="both", expand=True, padx=16, pady=16)

    calculator = ttk.Frame(tabs, padding=16)
    choices = ttk.Frame(tabs, padding=16)
    editor = ttk.Frame(tabs, padding=16)
    tabs.add(calculator, text="Калькулятор")
    tabs.add(choices, text="Варианты")
    tabs.add(editor, text="Текст")

    first = ttk.Entry(calculator, width=16)
    second = ttk.Entry(calculator, width=16)
    operation = ttk.Combobox(calculator, values=tuple(OPERATIONS), state="readonly", width=4)
    operation.current(0)
    first.grid(row=0, column=0, padx=4)
    operation.grid(row=0, column=1, padx=4)
    second.grid(row=0, column=2, padx=4)
    result = tk.StringVar(value="")

    def calculate():
        try:
            a = float(first.get().replace(",", "."))
            b = float(second.get().replace(",", "."))
            result.set(f"Результат: {OPERATIONS[operation.get()](a, b):g}")
        except ValueError:
            result.set("Введите два числа.")
        except ZeroDivisionError:
            result.set("Деление на ноль невозможно.")

    ttk.Button(calculator, text="Вычислить", command=calculate).grid(row=0, column=3, padx=4)
    ttk.Label(calculator, textvariable=result).grid(row=1, column=0, columnspan=4, pady=12)

    names = ("Первый", "Второй", "Третий")
    selected = [tk.BooleanVar() for _ in names]
    for name, flag in zip(names, selected):
        ttk.Checkbutton(choices, text=name, variable=flag).pack(anchor="w", pady=4)

    def show_selection():
        checked = [name.lower() for name, flag in zip(names, selected) if flag.get()]
        message = f"Вы выбрали: {', '.join(checked)}." if checked else "Ни один вариант не выбран."
        messagebox.showinfo("Выбор", message, parent=root)

    ttk.Button(choices, text="Показать выбор", command=show_selection).pack(anchor="w", pady=8)
    text = tk.Text(editor, wrap="word")
    text.pack(fill="both", expand=True)

    def open_file():
        path = filedialog.askopenfilename(parent=root, filetypes=[("Текст", "*.txt"), ("Все файлы", "*.*")])
        if path:
            try:
                content = Path(path).read_text(encoding="utf-8-sig")
            except UnicodeDecodeError:
                try:
                    content = Path(path).read_text(encoding="cp1251")
                except (OSError, UnicodeError) as error:
                    messagebox.showerror("Ошибка чтения", str(error), parent=root)
                    return
            except OSError as error:
                messagebox.showerror("Ошибка чтения", str(error), parent=root)
                return
            text.delete("1.0", "end")
            text.insert("1.0", content)
            tabs.select(editor)

    menu = tk.Menu(root)
    file_menu = tk.Menu(menu, tearoff=False)
    file_menu.add_command(label="Открыть текст", command=open_file)
    menu.add_cascade(label="Файл", menu=file_menu)
    root.configure(menu=menu)
    root.mainloop()


if __name__ == "__main__":
    main()

