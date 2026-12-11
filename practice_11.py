import json
import re
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from urllib.request import Request, urlopen

RANKING = {
    "1": "kubernetes/kubernetes",
    "2": "apache/spark",
    "3": "Microsoft/vscode",
    "4": "NixOS/nixpkgs",
    "5": "rust-lang/rust",
    "6": "firehol/blocklist-ipsets",
    "7": "openshift/origin",
    "8": "ansible/ansible",
    "9": "Automattic/wp-calypso",
    "0": "dotnet/corefx",
}
FIELDS = ("company", "created_at", "email", "id", "name", "url")


def get_json(path):
    request = Request(
        f"https://api.github.com/{path}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "Python-practice-11"},
    )
    with urlopen(request, timeout=10) as response:
        return json.load(response)


def owner_data(repository):
    if not re.fullmatch(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+", repository):
        raise ValueError("Введите имя в формате владелец/репозиторий.")
    repo_info = get_json(f"repos/{repository}")
    owner = get_json(f"users/{repo_info['owner']['login']}")
    return {field: owner.get(field) for field in FIELDS}


def main():
    root = tk.Tk()
    root.title("Данные владельца репозитория")
    root.geometry("640x370")
    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)

    digit = tk.StringVar(value="7")
    repository = tk.StringVar(value=RANKING["7"])
    selector = ttk.Combobox(frame, values=tuple(RANKING), textvariable=digit, width=3, state="readonly")
    ttk.Label(frame, text="Последняя цифра зачётки").grid(row=0, column=0, sticky="w")
    selector.grid(row=0, column=1, sticky="w")
    selector.bind("<<ComboboxSelected>>", lambda _: repository.set(RANKING[digit.get()]))
    ttk.Label(frame, text="Владелец/репозиторий").grid(row=1, column=0, sticky="w")
    ttk.Entry(frame, textvariable=repository).grid(row=1, column=1, sticky="ew", padx=8)
    output = tk.Text(frame, height=10, wrap="word", state="disabled")
    output.grid(row=2, column=0, columnspan=3, pady=12, sticky="nsew")
    frame.columnconfigure(1, weight=1)
    frame.rowconfigure(2, weight=1)

    def fetch():
        try:
            data = owner_data(repository.get().strip())
        except (OSError, ValueError, KeyError) as error:
            messagebox.showerror("Данные не получены", str(error), parent=root)
            return
        formatted = json.dumps(data, ensure_ascii=False, indent=2)
        output.configure(state="normal")
        output.delete("1.0", "end")
        output.insert("1.0", formatted)
        output.configure(state="disabled")
        filename = filedialog.asksaveasfilename(
            parent=root, defaultextension=".json", initialfile="github_owner.json",
            filetypes=[("JSON", "*.json")],
        )
        if filename:
            try:
                Path(filename).write_text(formatted + "\n", encoding="utf-8")
            except OSError as error:
                messagebox.showerror("Файл не сохранён", str(error), parent=root)

    ttk.Button(frame, text="Получить JSON", command=fetch).grid(row=1, column=2)
    root.mainloop()


if __name__ == "__main__":
    if sys.argv[1:] == ["--save"]:
        destination = Path(__file__).with_name("github_owner.json")
        try:
            data = owner_data(RANKING["7"])
            destination.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Результат сохранён в {destination.name}")
        except (OSError, ValueError, KeyError) as error:
            raise SystemExit(f"Не удалось сохранить данные: {error}")
    else:
        main()

