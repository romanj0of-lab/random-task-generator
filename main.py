import json
import os
import random
import tkinter as tk
from tkinter import messagebox, ttk

# Имя файла для сохранения истории
DATA_FILE = "task_history.json"

# Предопределенный список задач (Задача, Категория)
DEFAULT_TASKS = [
    ("Прочитать статью по Python", "Учёба"),
    ("Сделать зарядку 10 минут", "Спорт"),
    ("Разобрать почту", "Работа"),
    ("Повторить английские слова", "Учёба"),
    ("Пробежка на улице", "Спорт"),
    ("Подготовить план недели", "Работа"),
]


class TaskGeneratorApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.root.geometry("500x600")

        self.history = []
        self.load_history()

        self.create_widgets()
        self.update_history_list()

    def create_widgets(self):
        # --- Блок генерации ---
        gen_frame = tk.LabelFrame(self.root, text="Генератор", padding=10)
        gen_frame.pack(fill="x", padx=10, pady=5)

        self.lbl_task = tk.Label(
            gen_frame,
            text="Нажмите кнопку для выбора задачи",
            font=("Arial", 11, "italic"),
            wraplength=450,
        )
        self.lbl_task.pack(pady=10)

        btn_generate = tk.Button(
            gen_frame,
            text="🎲 Сгенерировать задачу",
            bg="#4CAF50",
            fg="white",
            command=self.generate_task,
        )
        btn_generate.pack(pady=5)

        # --- Блок добавления своей задачи ---
        add_frame = tk.LabelFrame(
            self.root, text="Добавить свою задачу", padding=10
        )
        add_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(add_frame, text="Текст задачи:").grid(
            row=0, column=0, sticky="w"
        )
        self.ent_task = tk.Entry(add_frame, width=30)
        self.ent_task.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(add_frame, text="Категория:").grid(row=1, column=0, sticky="w")
        self.cmb_category = ttk.Combobox(
            add_frame, values=["Учёба", "Спорт", "Работа"], state="readonly"
        )
        self.cmb_category.set("Учёба")
        self.cmb_category.grid(row=1, column=1, padx=5, pady=5)

        btn_add = tk.Button(
            add_frame, text="Добавить", command=self.add_custom_task
        )
        btn_add.grid(row=0, column=2, rowspan=2, padx=10, sticky="ns")

        # --- Блок истории и фильтрации ---
        hist_frame = tk.LabelFrame(
            self.root, text="История задач", padding=10
        )
        hist_frame.pack(fill="both", expand=True, padx=10, pady=5)

        filter_frame = tk.Frame(hist_frame)
        filter_frame.pack(fill="x", pady=5)

        tk.Label(filter_frame, text="Фильтр:").pack(side="left")
        self.cmb_filter = ttk.Combobox(
            filter_frame,
            values=["Все", "Учёба", "Спорт", "Работа"],
            state="readonly",
            width=15,
        )
        self.cmb_filter.set("Все")
        self.cmb_filter.pack(side="left", padx=5)
        self.cmb_filter.bind("<<ComboboxSelected>>", self.update_history_list)

        btn_clear = tk.Button(
            filter_frame, text="Очистить историю", command=self.clear_history
        )
        btn_clear.pack(side="right")

        self.lst_history = tk.Listbox(hist_frame, font=("Arial", 10))
        self.lst_history.pack(fill="both", expand=True, pady=5)

    def generate_task(self):
        # Выбираем случайную задачу из списка доступных
        task_text, category = random.choice(DEFAULT_TASKS)
        self.lbl_task.config(
            text=f"[{category}] {task_text}", font=("Arial", 12, "bold")
        )

        # Добавляем в историю
        self.history.append({"task": task_text, "category": category})
        self.save_history()
        self.update_history_list()

    def add_custom_task(self):
        task_text = self.ent_task.get().strip()
        category = self.cmb_category.get()

        # Валидация: проверка на пустую строку
        if not task_text:
            messagebox.showwarning("Ошибка ввода", "Задача не может быть пустой!")
            return

        # Добавляем в список доступных для генерации и сразу в историю
        DEFAULT_TASKS.append((task_text, category))
        self.history.append({"task": task_text, "category": category})

        self.ent_task.delete(0, tk.END)
        self.save_history()
        self.update_history_list()
        messagebox.showinfo("Успех", f"Задача '{task_text}' добавлена!")

    def update_history_list(self, event=None):
        self.lst_history.delete(0, tk.END)
        filter_val = self.cmb_filter.get()

        for item in reversed(self.history):
            if filter_val == "Все" or item["category"] == filter_val:
                self.lst_history.insert(
                    tk.END, f" [{item['category']}] {item['task']}"
                )

    def save_history(self):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=4)
        except Exception as e:
            messagebox.showerror("Ошибка сохранения", str(e))

    def load_history(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    self.history = json.load(f)
            except Exception:
                self.history = []

    def clear_history(self):
        if messagebox.askyesno(
            "Подтверждение", "Вы уверены, что хотите очистить всю историю?"
        ):
            self.history = []
            self.save_history()
            self.update_history_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()