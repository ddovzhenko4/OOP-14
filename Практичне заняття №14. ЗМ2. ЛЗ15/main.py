import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

DB_NAME = "automatch_lab14.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS автомобілі (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            марка_модель TEXT NOT NULL,
            рік INTEGER NOT NULL,
            паливо TEXT NOT NULL,
            кпп TEXT NOT NULL,
            пробіг INTEGER NOT NULL,
            ціна REAL NOT NULL,
            опис TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS клієнти (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            піб TEXT NOT NULL,
            телефон TEXT NOT NULL UNIQUE,
            місто TEXT NOT NULL,
            інфо TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS угоди_купівлі (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            авто_id INTEGER NOT NULL,
            клієнт_id INTEGER NOT NULL,
            дата_оформлення TEXT NOT NULL,
            оплачено INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (авто_id) REFERENCES автомобілі(id) ON DELETE CASCADE,
            FOREIGN KEY (клієнт_id) REFERENCES клієнти(id) ON DELETE CASCADE
        )
    """)

    cur.execute("SELECT COUNT(*) FROM автомобілі")
    if cur.fetchone()[0] == 0:
        cars = [
            ("Volkswagen Passat B8", 2018, "Дизель", "Робот (DSG)", 145, 16500.0,
             "Двигун 2.0 TDI, рідний пробіг, повна сервісна історія, адаптивний круїз."),
            ("Ford Fusion", 2017, "Бензин", "Автомат", 118, 13200.0,
             "Комфортний седан, камера заднього виду, клімат-контроль."),
            ("Toyota Camry 70", 2020, "Гібрид", "Варіатор", 82, 23800.0,
             "Економічна гібридна установка, шкіряний салон, підігрів сидінь."),
            ("Skoda Octavia A7", 2019, "Дизель", "Механіка", 160, 14900.0,
             "Універсал, надійний двигун 1.6 TDI, мінімальна витрата пального."),
            ("Renault Megane IV", 2018, "Дизель", "Робот (DSG)", 152, 11800.0,
             "Свіжопригнаний, LED-оптика, двозонний клімат."),
            ("Mazda CX-5", 2019, "Бензин", "Автомат", 94, 21500.0,
             "Повний привід, система контролю сліпих зон, безключовий доступ."),
            ("Hyundai Tucson", 2021, "Бензин", "Автомат", 64, 22900.0,
             "Офіційний автомобіль, сервісна книжка, підігрів керма."),
            ("BMW 320d F30", 2016, "Дизель", "Автомат", 175, 17400.0,
             "Задній привід, спортивні сидіння, навігація Professional."),
            ("Audi A4 B9", 2017, "Бензин", "Робот (DSG)", 130, 18900.0,
             "Віртуальна панель приладів, тризонний клімат-контроль."),
            ("Nissan Leaf", 2019, "Електро", "Автомат", 71, 14500.0,
             "Батарея 40 кВт·год (залишок SOH 89%), тепловий насос, запас ходу 240 км.")
        ]
        cur.executemany("""
            INSERT INTO автомобілі (марка_модель, рік, паливо, кпп, пробіг, ціна, опис)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, cars)

        clients = [
            ("Коваленко Олег Іванович", "+380671234567", "Київ",
             "Паспорт КМ №123456, зацікавлений у купівлі дизельного седана."),
            ("Мельник Андрій Петрович", "+380509876543", "Львів",
             "Постійний клієнт автосалону."),
            ("Бондаренко Ірина Сергіївна", "+380935554433", "Бровари",
             "Оплата безготівковим розрахунком."),
            ("Ткаченко Дмитро Олександрович", "+380662345678", "Київ",
             "Покупка для корпоративного автопарку."),
            ("Кравчук Наталія Вікторівна", "+380973456789", "Вінниця",
             "Бронювання автомобіля до кінця тижня."),
            ("Шевченко Тарас Миколайович", "+380504567890", "Полтава",
             "Повна оплата готівкою."),
            ("Олійник Максим Володимирович", "+380635678901", "Чернігів",
             "Замовлено додаткову діагностику."),
            ("Савченко Олена Григорівна", "+380986789012", "Київ",
             "Купівля електромобіля для міста."),
            ("Поліщук Артем Юрійович", "+380687890123", "Житомир",
             "Оформлення через лізингову програму."),
            ("Мороз Вікторія Богданівна", "+380958901234", "Івано-Франківськ",
             "Планує покупку в кредит через банк-партнер.")
        ]
        cur.executemany("""
            INSERT INTO клієнти (піб, телефон, місто, інфо)
            VALUES (?, ?, ?, ?)
        """, clients)

        deals = [
            (1, 1, "2026-11-18", 1),
            (3, 3, "2026-11-21", 1),
            (4, 4, "2026-11-24", 1),
            (2, 5, "2026-11-27", 0),
            (6, 6, "2026-11-30", 1),
            (5, 2, "2026-12-02", 1),
            (8, 9, "2026-12-04", 0),
            (10, 8, "2026-12-05", 1),
            (7, 7, "2026-12-07", 1),
        ]
        cur.executemany("""
            INSERT INTO угоди_купівлі (авто_id, клієнт_id, дата_оформлення, оплачено)
            VALUES (?, ?, ?, ?)
        """, deals)

    conn.commit()
    conn.close()


class AutoMatchLab14App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AutoMatch — Програмне керування БД та SQL-запити")
        self.geometry("1200x760")
        self.minsize(1100, 700)

        # Стан навігаторів для Вкладки 1
        self.cars_records = []
        self.car_idx = 0
        self.deals_records = []
        self.deal_idx = 0
        self.deal_mode = "VIEW"
        self.lookup_enabled = True

        # Словники Lookup
        self.car_lookup_map = {}
        self.client_lookup_map = {}

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=8)

        self.build_tab1_form_navigation()
        self.build_tab2_sequential_view()
        self.build_tab3_master_detail_calc()
        self.build_tab4_sort_filter()
        self.build_tab5_locate_lookup()
        self.build_tab6_sql_queries()

        self.refresh_all_data()

    def refresh_all_data(self):
        self.load_form_datasets()
        self.refresh_master_detail_tables()
        self.refresh_calculated_tables()
        self.apply_cars_sort_filter()
        self.apply_deals_sort_filter()
        self.refresh_locate_tab()

    # ВКЛАДКА 1: Завдання 1–5
    def build_tab1_form_navigation(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="1. Форма та навігація")

        top_frame = ttk.Frame(tab)
        top_frame.pack(fill="both", expand=True, padx=10, pady=10)
        top_frame.columnconfigure(0, weight=1)
        top_frame.columnconfigure(1, weight=1)

        # Ліва панель: Головна таблиця «Автомобілі»
        car_box = ttk.LabelFrame(top_frame, text="Головна таблиця «Автомобілі» (подання у вигляді форми)")
        car_box.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        self.car_vars = {
            "id": tk.StringVar(),
            "марка_модель": tk.StringVar(),
            "рік": tk.StringVar(),
            "паливо": tk.StringVar(),
            "кпп": tk.StringVar(),
            "пробіг": tk.StringVar(),
            "ціна": tk.StringVar(),
        }

        fields_info = [
            ("Код автомобіля (PK):", "id"),
            ("Марка та модель:", "марка_модель"),
            ("Рік випуску:", "рік"),
            ("Тип пального:", "паливо"),
            ("Коробка передач:", "кпп"),
            ("Пробіг (тис. км):", "пробіг"),
            ("Ціна ($):", "ціна"),
        ]

        for r, (label_text, key) in enumerate(fields_info):
            ttk.Label(car_box, text=label_text, width=22).grid(row=r, column=0, sticky="w", padx=10, pady=5)
            ent = ttk.Entry(car_box, textvariable=self.car_vars[key], state="readonly", width=34)
            ent.grid(row=r, column=1, sticky="ew", padx=10, pady=5)

        ttk.Label(car_box, text="Опис та комплектація (Memo):").grid(row=7, column=0, sticky="nw", padx=10, pady=5)
        self.car_memo = tk.Text(car_box, height=5, width=34, state="disabled", wrap="word")
        self.car_memo.grid(row=7, column=1, sticky="ew", padx=10, pady=5)

        self.car_pos_label = ttk.Label(car_box, text="Запис: 0 із 0", font=("Segoe UI", 9, "bold"))
        self.car_pos_label.grid(row=8, column=0, columnspan=2, pady=(10, 4))

        nav_car_frame = ttk.Frame(car_box)
        nav_car_frame.grid(row=9, column=0, columnspan=2, pady=6)
        ttk.Button(nav_car_frame, text="|< First", width=9, command=self.car_first).pack(side="left", padx=2)
        ttk.Button(nav_car_frame, text="< Prior", width=9, command=self.car_prior).pack(side="left", padx=2)
        ttk.Button(nav_car_frame, text="Next >", width=9, command=self.car_next).pack(side="left", padx=2)
        ttk.Button(nav_car_frame, text="Last >|", width=9, command=self.car_last).pack(side="left", padx=2)
        ttk.Button(nav_car_frame, text="MoveBy(-2)", width=10, command=lambda: self.car_move_by(-2)).pack(side="left", padx=2)
        ttk.Button(nav_car_frame, text="MoveBy(+2)", width=10, command=lambda: self.car_move_by(2)).pack(side="left", padx=2)

        # Права панель: Підпорядкована таблиця «Угоди_купівлі» + Lookup
        deal_box = ttk.LabelFrame(top_frame, text="Підпорядкована таблиця «Угоди_купівлі» (DBLookupComboBox та CRUD)")
        deal_box.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

        self.deal_id_var = tk.StringVar()
        self.deal_car_id_var = tk.StringVar()
        self.deal_car_lookup_var = tk.StringVar()
        self.deal_client_id_var = tk.StringVar()
        self.deal_client_lookup_var = tk.StringVar()
        self.deal_date_var = tk.StringVar()
        self.deal_paid_var = tk.IntVar()

        ttk.Label(deal_box, text="Код угоди (PK):", width=24).grid(row=0, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(deal_box, textvariable=self.deal_id_var, state="readonly", width=34).grid(row=0, column=1, sticky="ew", padx=10, pady=5)

        ttk.Label(deal_box, text="Код авто (FK):", width=24).grid(row=1, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(deal_box, textvariable=self.deal_car_id_var, state="readonly", width=34).grid(row=1, column=1, sticky="ew", padx=10, pady=5)

        ttk.Label(deal_box, text="Автомобіль (Lookup):", width=24).grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.cb_deal_car = ttk.Combobox(deal_box, textvariable=self.deal_car_lookup_var, state="readonly", width=32)
        self.cb_deal_car.grid(row=2, column=1, sticky="ew", padx=10, pady=5)
        self.cb_deal_car.bind("<<ComboboxSelected>>", self.on_deal_car_selected)

        ttk.Label(deal_box, text="Код клієнта (FK):", width=24).grid(row=3, column=0, sticky="w", padx=10, pady=5)
        ttk.Entry(deal_box, textvariable=self.deal_client_id_var, state="readonly", width=34).grid(row=3, column=1, sticky="ew", padx=10, pady=5)

        ttk.Label(deal_box, text="ПІБ клієнта (Lookup):", width=24).grid(row=4, column=0, sticky="w", padx=10, pady=5)
        self.cb_deal_client = ttk.Combobox(deal_box, textvariable=self.deal_client_lookup_var, state="readonly", width=32)
        self.cb_deal_client.grid(row=4, column=1, sticky="ew", padx=10, pady=5)
        self.cb_deal_client.bind("<<ComboboxSelected>>", self.on_deal_client_selected)

        ttk.Label(deal_box, text="Дата оформлення:", width=24).grid(row=5, column=0, sticky="w", padx=10, pady=5)
        self.ent_deal_date = ttk.Entry(deal_box, textvariable=self.deal_date_var, state="readonly", width=34)
        self.ent_deal_date.grid(row=5, column=1, sticky="ew", padx=10, pady=5)

        ttk.Label(deal_box, text="Статус оплати:", width=24).grid(row=6, column=0, sticky="w", padx=10, pady=5)
        self.chk_deal_paid = ttk.Checkbutton(deal_box, text="Оплачено повністю", variable=self.deal_paid_var, state="disabled")
        self.chk_deal_paid.grid(row=6, column=1, sticky="w", padx=10, pady=5)

        self.deal_pos_label = ttk.Label(deal_box, text="Угода: 0 із 0 | Режим: Перегляд", font=("Segoe UI", 9, "bold"))
        self.deal_pos_label.grid(row=7, column=0, columnspan=2, pady=(10, 4))

        nav_deal_frame = ttk.Frame(deal_box)
        nav_deal_frame.grid(row=8, column=0, columnspan=2, pady=4)
        ttk.Button(nav_deal_frame, text="|< First", width=10, command=self.deal_first).pack(side="left", padx=3)
        ttk.Button(nav_deal_frame, text="< Prior", width=10, command=self.deal_prior).pack(side="left", padx=3)
        ttk.Button(nav_deal_frame, text="Next >", width=10, command=self.deal_next).pack(side="left", padx=3)
        ttk.Button(nav_deal_frame, text="Last >|", width=10, command=self.deal_last).pack(side="left", padx=3)

        crud_frame = ttk.LabelFrame(deal_box, text="Програмне керування даними (Insert / Edit / Delete / Post / Cancel)")
        crud_frame.grid(row=9, column=0, columnspan=2, sticky="ew", padx=10, pady=8)

        self.btn_insert = ttk.Button(crud_frame, text="Додати", width=12, command=self.deal_insert_mode)
        self.btn_edit = ttk.Button(crud_frame, text="Редагувати", width=12, command=self.deal_edit_mode)
        self.btn_delete = ttk.Button(crud_frame, text="Видалити", width=12, command=self.deal_delete)
        self.btn_post = ttk.Button(crud_frame, text="Зберегти", width=12, command=self.deal_post, state="disabled")
        self.btn_cancel = ttk.Button(crud_frame, text="Скасувати", width=12, command=self.deal_cancel, state="disabled")

        self.btn_insert.grid(row=0, column=0, padx=4, pady=5)
        self.btn_edit.grid(row=0, column=1, padx=4, pady=5)
        self.btn_delete.grid(row=0, column=2, padx=4, pady=5)
        self.btn_post.grid(row=1, column=0, padx=4, pady=5)
        self.btn_cancel.grid(row=1, column=1, padx=4, pady=5)

        link_frame = ttk.LabelFrame(deal_box, text="Керування Lookup-зв'язками")
        link_frame.grid(row=10, column=0, columnspan=2, sticky="ew", padx=10, pady=6)
        ttk.Button(link_frame, text="Роз'єднати таблиці (Lookup = NULL)", command=self.disconnect_lookups).pack(side="left", padx=8, pady=5)
        ttk.Button(link_frame, text="Встановити зв'язок (Lookup ON)", command=self.connect_lookups).pack(side="left", padx=8, pady=5)

    def load_form_datasets(self):
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT id, марка_модель, рік, паливо, кпп, пробіг, ціна, опис FROM автомобілі ORDER BY id")
        self.cars_records = cur.fetchall()

        cur.execute("SELECT id, піб, телефон FROM клієнти ORDER BY id")
        clients = cur.fetchall()

        cur.execute("SELECT id, авто_id, клієнт_id, дата_оформлення, оплачено FROM угоди_купівлі ORDER BY id")
        self.deals_records = cur.fetchall()
        conn.close()

        self.car_lookup_map = {f"{c[1]} ({c[2]}, {c[6]}$)": c[0] for c in self.cars_records}
        self.client_lookup_map = {f"{cl[1]} ({cl[2]})": cl[0] for cl in clients}

        if self.lookup_enabled:
            self.cb_deal_car["values"] = list(self.car_lookup_map.keys())
            self.cb_deal_client["values"] = list(self.client_lookup_map.keys())

        if self.cars_records:
            self.car_idx = max(0, min(self.car_idx, len(self.cars_records) - 1))
            self.display_current_car()
        if self.deals_records:
            self.deal_idx = max(0, min(self.deal_idx, len(self.deals_records) - 1))
            self.display_current_deal()

    def display_current_car(self):
        if not self.cars_records:
            return
        rec = self.cars_records[self.car_idx]
        keys = ["id", "марка_модель", "рік", "паливо", "кпп", "пробіг", "ціна"]
        for i, k in enumerate(keys):
            self.car_vars[k].set(str(rec[i]))

        self.car_memo.config(state="normal")
        self.car_memo.delete("1.0", tk.END)
        self.car_memo.insert("1.0", rec[7] or "")
        self.car_memo.config(state="disabled")

        self.car_pos_label.config(text=f"Запис: {self.car_idx + 1} із {len(self.cars_records)}")

    def car_first(self):
        self.car_idx = 0
        self.display_current_car()

    def car_last(self):
        if self.cars_records:
            self.car_idx = len(self.cars_records) - 1
            self.display_current_car()

    def car_prior(self):
        if self.car_idx > 0:
            self.car_idx -= 1
            self.display_current_car()

    def car_next(self):
        if self.car_idx < len(self.cars_records) - 1:
            self.car_idx += 1
            self.display_current_car()

    def car_move_by(self, step):
        if not self.cars_records:
            return
        self.car_idx = max(0, min(len(self.cars_records) - 1, self.car_idx + step))
        self.display_current_car()

    def display_current_deal(self):
        if not self.deals_records:
            self.deal_id_var.set("")
            self.deal_car_id_var.set("")
            self.deal_car_lookup_var.set("")
            self.deal_client_id_var.set("")
            self.deal_client_lookup_var.set("")
            self.deal_date_var.set("")
            self.deal_paid_var.set(0)
            self.deal_pos_label.config(text="Угода: 0 із 0")
            return

        rec = self.deals_records[self.deal_idx]
        deal_id, car_id, client_id, date_str, paid = rec
        self.deal_id_var.set(str(deal_id))
        self.deal_car_id_var.set(str(car_id))
        self.deal_client_id_var.set(str(client_id))
        self.deal_date_var.set(date_str)
        self.deal_paid_var.set(paid)

        if self.lookup_enabled:
            car_label = next((k for k, v in self.car_lookup_map.items() if v == car_id), "")
            client_label = next((k for k, v in self.client_lookup_map.items() if v == client_id), "")
            self.deal_car_lookup_var.set(car_label)
            self.deal_client_lookup_var.set(client_label)
        else:
            self.deal_car_lookup_var.set("")
            self.deal_client_lookup_var.set("")

        # Синхронізація лівої форми авто з обраною угодою
        for idx, c in enumerate(self.cars_records):
            if c[0] == car_id:
                self.car_idx = idx
                self.display_current_car()
                break

        mode_ua = {"VIEW": "Перегляд", "INSERT": "Додавання", "EDIT": "Редагування"}[self.deal_mode]
        self.deal_pos_label.config(text=f"Угода: {self.deal_idx + 1} із {len(self.deals_records)} | Режим: {mode_ua}")

    def deal_first(self):
        if self.deal_mode != "VIEW":
            return
        self.deal_idx = 0
        self.display_current_deal()

    def deal_last(self):
        if self.deal_mode != "VIEW" or not self.deals_records:
            return
        self.deal_idx = len(self.deals_records) - 1
        self.display_current_deal()

    def deal_prior(self):
        if self.deal_mode != "VIEW":
            return
        if self.deal_idx > 0:
            self.deal_idx -= 1
            self.display_current_deal()

    def deal_next(self):
        if self.deal_mode != "VIEW":
            return
        if self.deal_idx < len(self.deals_records) - 1:
            self.deal_idx += 1
            self.display_current_deal()

    def set_deal_controls_state(self, editing: bool):
        self.ent_deal_date.config(state="normal" if editing else "readonly")
        self.chk_deal_paid.config(state="normal" if editing else "disabled")
        self.btn_insert.config(state="disabled" if editing else "normal")
        self.btn_edit.config(state="disabled" if editing else "normal")
        self.btn_delete.config(state="disabled" if editing else "normal")
        self.btn_post.config(state="normal" if editing else "disabled")
        self.btn_cancel.config(state="normal" if editing else "disabled")

    def on_deal_car_selected(self, _event=None):
        if not self.lookup_enabled:
            return
        car_id = self.car_lookup_map.get(self.deal_car_lookup_var.get())
        if car_id:
            self.deal_car_id_var.set(str(car_id))
            for idx, c in enumerate(self.cars_records):
                if c[0] == car_id:
                    self.car_idx = idx
                    self.display_current_car()
                    break

    def on_deal_client_selected(self, _event=None):
        if not self.lookup_enabled:
            return
        client_id = self.client_lookup_map.get(self.deal_client_lookup_var.get())
        if client_id:
            self.deal_client_id_var.set(str(client_id))

    def deal_insert_mode(self):
        if not self.lookup_enabled:
            messagebox.showwarning("Увага", "Спочатку встановіть Lookup-зв'язки!")
            return
        self.deal_mode = "INSERT"
        self.set_deal_controls_state(True)
        self.deal_id_var.set("(новий запис)")
        # Початкове значення дати
        self.deal_date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self.deal_paid_var.set(0)
        if self.cb_deal_car["values"]:
            self.cb_deal_car.current(0)
            self.on_deal_car_selected()
        if self.cb_deal_client["values"]:
            self.cb_deal_client.current(0)
            self.on_deal_client_selected()
        self.deal_pos_label.config(text="Режим: Додавання нового запису")

    def deal_edit_mode(self):
        if not self.deals_records:
            return
        self.deal_mode = "EDIT"
        self.set_deal_controls_state(True)
        self.deal_pos_label.config(text=f"Угода: {self.deal_idx + 1} із {len(self.deals_records)} | Режим: Редагування")

    def deal_post(self):
        try:
            car_id = int(self.deal_car_id_var.get())
            client_id = int(self.deal_client_id_var.get())
            date_str = self.deal_date_var.get().strip()
            datetime.strptime(date_str, "%Y-%m-%d")
            paid = int(self.deal_paid_var.get())
        except Exception:
            messagebox.showerror("Помилка валідації", "Перевірте коректність вибору авто, клієнта та дати (РРРР-ММ-ДД)!")
            return

        conn = get_connection()
        cur = conn.cursor()
        if self.deal_mode == "INSERT":
            cur.execute("""
                INSERT INTO угоди_купівлі (авто_id, клієнт_id, дата_оформлення, оплачено)
                VALUES (?, ?, ?, ?)
            """, (car_id, client_id, date_str, paid))
            conn.commit()
            conn.close()
            self.deal_mode = "VIEW"
            self.set_deal_controls_state(False)
            self.refresh_all_data()
            self.deal_last()
            messagebox.showinfo("Збережено", "Нову угоду успішно додано до БД!")
        elif self.deal_mode == "EDIT":
            deal_id = int(self.deal_id_var.get())
            cur.execute("""
                UPDATE угоди_купівлі
                SET авто_id = ?, клієнт_id = ?, дата_оформлення = ?, оплачено = ?
                WHERE id = ?
            """, (car_id, client_id, date_str, paid, deal_id))
            conn.commit()
            conn.close()
            self.deal_mode = "VIEW"
            self.set_deal_controls_state(False)
            self.refresh_all_data()
            messagebox.showinfo("Збережено", f"Зміни в угоді №{deal_id} збережено!")

    def deal_cancel(self):
        self.deal_mode = "VIEW"
        self.set_deal_controls_state(False)
        self.display_current_deal()

    def deal_delete(self):
        if not self.deals_records:
            return
        deal_id = self.deals_records[self.deal_idx][0]
        car_name = self.deal_car_lookup_var.get() or f"ID {self.deal_car_id_var.get()}"
        if messagebox.askokcancel("Увага!!!", f"Ви дійсно бажаєте видалити угоду №{deal_id}\n({car_name})?"):
            conn = get_connection()
            conn.execute("DELETE FROM угоди_купівлі WHERE id = ?", (deal_id,))
            conn.commit()
            conn.close()
            self.refresh_all_data()

    def disconnect_lookups(self):
        self.lookup_enabled = False
        self.cb_deal_car["values"] = []
        self.cb_deal_client["values"] = []
        self.deal_car_lookup_var.set("")
        self.deal_client_lookup_var.set("")

    def connect_lookups(self):
        self.lookup_enabled = True
        self.load_form_datasets()

    # ВКЛАДКА 2: ПОСЛІДОВНИЙ ПЕРЕГЛЯД ЗАПИСІВ
    def build_tab2_sequential_view(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="2. Перегляд (EOF / BOF)")

        container = ttk.Frame(tab)
        container.pack(fill="both", expand=True, padx=15, pady=15)
        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)
        container.rowconfigure(0, weight=1)

        left_box = ttk.LabelFrame(container, text="Прямий прохід (First → Next → поки не EOF)")
        left_box.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        self.memo_forward = tk.Text(left_box, font=("Consolas", 10), wrap="none")
        self.memo_forward.pack(fill="both", expand=True, padx=8, pady=8)
        ttk.Button(left_box, text="Перегляд від початку до кінця", command=self.traverse_forward).pack(pady=(0, 10))

        right_box = ttk.LabelFrame(container, text="Зворотний прохід (Last → Prior → поки не BOF)")
        right_box.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
        self.memo_backward = tk.Text(right_box, font=("Consolas", 10), wrap="none")
        self.memo_backward.pack(fill="both", expand=True, padx=8, pady=8)
        ttk.Button(right_box, text="Перегляд від кінця до початку", command=self.traverse_backward).pack(pady=(0, 10))

    def traverse_forward(self):
        self.memo_forward.delete("1.0", tk.END)
        if not self.cars_records:
            self.memo_forward.insert(tk.END, "Набір даних порожній!")
            return
        cursor = 0
        while cursor < len(self.cars_records):
            rec = self.cars_records[cursor]
            self.memo_forward.insert(tk.END, f"{rec[0]:02d}. {rec[1]} — {rec[3]} ({rec[2]} р.)\n")
            cursor += 1

    def traverse_backward(self):
        self.memo_backward.delete("1.0", tk.END)
        if not self.cars_records:
            self.memo_backward.insert(tk.END, "Набір даних порожній!")
            return
        cursor = len(self.cars_records) - 1
        while cursor >= 0:
            rec = self.cars_records[cursor]
            self.memo_backward.insert(tk.END, f"{rec[1]} — {rec[6]:.0f} $ (пробіг {rec[5]} тис. км)\n")
            cursor -= 1

    # ВКЛАДКА 3: ЗВ'ЯЗКИ ТА ОБЧИСЛЮВАНІ ПОЛЯ
    def build_tab3_master_detail_calc(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="3. Зв'язки та обчислювані поля")

        sub_nb = ttk.Notebook(tab)
        sub_nb.pack(fill="both", expand=True, padx=8, pady=8)

        md_frame = ttk.Frame(sub_nb)
        sub_nb.add(md_frame, text="Зв'язки таблиць (Master–Detail)")

        masters_row = ttk.Frame(md_frame)
        masters_row.pack(fill="both", expand=True, padx=6, pady=6)
        masters_row.columnconfigure(0, weight=1)
        masters_row.columnconfigure(1, weight=1)

        car_m_box = ttk.LabelFrame(masters_row, text="Головна таблиця 1: Автомобілі")
        car_m_box.grid(row=0, column=0, sticky="nsew", padx=(0, 4))
        self.tree_md_cars = ttk.Treeview(car_m_box, columns=("id", "model", "fuel", "price"), show="headings", height=6)
        for col, text, w in [("id", "Код", 45), ("model", "Марка і модель", 180), ("fuel", "Паливо", 85), ("price", "Ціна ($)", 85)]:
            self.tree_md_cars.heading(col, text=text)
            self.tree_md_cars.column(col, width=w)
        self.tree_md_cars.pack(fill="both", expand=True, padx=4, pady=4)
        self.tree_md_cars.bind("<<TreeviewSelect>>", self.on_md_car_select)

        cli_m_box = ttk.LabelFrame(masters_row, text="Головна таблиця 2: Клієнти")
        cli_m_box.grid(row=0, column=1, sticky="nsew", padx=(4, 0))
        self.tree_md_clients = ttk.Treeview(cli_m_box, columns=("id", "pib", "city"), show="headings", height=6)
        for col, text, w in [("id", "Код", 45), ("pib", "ПІБ клієнта", 210), ("city", "Місто", 110)]:
            self.tree_md_clients.heading(col, text=text)
            self.tree_md_clients.column(col, width=w)
        self.tree_md_clients.pack(fill="both", expand=True, padx=4, pady=4)
        self.tree_md_clients.bind("<<TreeviewSelect>>", self.on_md_client_select)

        btn_md_bar = ttk.Frame(md_frame)
        btn_md_bar.pack(fill="x", padx=6, pady=4)
        self.md_mode_var = tk.StringVar(value="NONE")
        self.md_status_lbl = ttk.Label(btn_md_bar, text="Режим зв'язку: Вільний (показано всі угоди)", font=("Segoe UI", 9, "bold"))
        self.md_status_lbl.pack(side="right", padx=10)

        ttk.Button(btn_md_bar, text="Зв'язок з автомобілями", command=self.set_md_car_mode).pack(side="left", padx=4)
        ttk.Button(btn_md_bar, text="Зв'язок з клієнтами", command=self.set_md_client_mode).pack(side="left", padx=4)
        ttk.Button(btn_md_bar, text="Прибрати зв'язки", command=self.clear_md_mode).pack(side="left", padx=4)

        detail_box = ttk.LabelFrame(md_frame, text="Підпорядкована таблиця: Угоди_купівлі (відфільтрована за ключем)")
        detail_box.pack(fill="both", expand=True, padx=6, pady=6)
        self.tree_md_deals = ttk.Treeview(detail_box, columns=("id", "car_id", "car", "cli_id", "cli", "date", "paid"), show="headings", height=7)
        for col, text, w in [
            ("id", "Код угоди", 75), ("car_id", "Код авто", 70), ("car", "Автомобіль", 180),
            ("cli_id", "Код клієнта", 80), ("cli", "ПІБ клієнта", 210), ("date", "Дата", 100), ("paid", "Оплачено", 80)
        ]:
            self.tree_md_deals.heading(col, text=text)
            self.tree_md_deals.column(col, width=w)
        self.tree_md_deals.pack(fill="both", expand=True, padx=4, pady=4)

        # Підвкладка 3.2: Обчислювані поля (Calculated)
        calc_frame = ttk.Frame(sub_nb)
        sub_nb.add(calc_frame, text="Обчислювані поля (Calculated)")

        top_calc = ttk.LabelFrame(calc_frame, text="Обчислювані поля головної таблиці «Автомобілі» (OnCalcFields)")
        top_calc.pack(fill="both", expand=True, padx=6, pady=6)
        self.tree_calc_cars = ttk.Treeview(
            top_calc,
            columns=("id", "model", "year", "price", "pricelist", "age"),
            show="headings",
            height=7
        )
        for col, text, w in [
            ("id", "Код", 50), ("model", "Марка і модель", 180), ("year", "Рік", 70),
            ("price", "Базова ціна ($)", 110),
            ("pricelist", "Прайс_лист (Calculated)", 250),
            ("age", "Вік_авто (Calculated)", 150)
        ]:
            self.tree_calc_cars.heading(col, text=text)
            self.tree_calc_cars.column(col, width=w)
        self.tree_calc_cars.pack(fill="both", expand=True, padx=4, pady=4)

        bot_calc = ttk.LabelFrame(calc_frame, text="Обчислюване поле підпорядкованої таблиці «Угоди_купівлі» (Lookup Ціна + Комісія 5%)")
        bot_calc.pack(fill="both", expand=True, padx=6, pady=6)
        self.tree_calc_deals = ttk.Treeview(
            bot_calc,
            columns=("id", "car", "cli", "base_price", "commission", "total_sum"),
            show="headings",
            height=7
        )
        for col, text, w in [
            ("id", "Код угоди", 80), ("car", "Автомобіль", 180), ("cli", "Покупець", 210),
            ("base_price", "Ціна авто (Lookup $)", 140),
            ("commission", "Оформлення 5% (Calc $)", 150),
            ("total_sum", "Підсумкова_сума (Calc $)", 160)
        ]:
            self.tree_calc_deals.heading(col, text=text)
            self.tree_calc_deals.column(col, width=w)
        self.tree_calc_deals.pack(fill="both", expand=True, padx=4, pady=4)

    def refresh_master_detail_tables(self):
        for t in (self.tree_md_cars, self.tree_md_clients):
            for i in t.get_children():
                t.delete(i)

        conn = get_connection()
        cur = conn.cursor()
        for row in cur.execute("SELECT id, марка_модель, паливо, ціна FROM автомобілі ORDER BY id"):
            self.tree_md_cars.insert("", tk.END, values=row)
        for row in cur.execute("SELECT id, піб, місто FROM клієнти ORDER BY id"):
            self.tree_md_clients.insert("", tk.END, values=row)
        conn.close()
        self.load_md_deals()

    def set_md_car_mode(self):
        self.md_mode_var.set("CAR")
        self.md_status_lbl.config(text="Режим зв'язку: MasterSource = Автомобілі (MasterFields = авто_id)")
        self.on_md_car_select()

    def set_md_client_mode(self):
        self.md_mode_var.set("CLIENT")
        self.md_status_lbl.config(text="Режим зв'язку: MasterSource = Клієнти (MasterFields = клієнт_id)")
        self.on_md_client_select()

    def clear_md_mode(self):
        self.md_mode_var.set("NONE")
        self.md_status_lbl.config(text="Режим зв'язку: Вільний (показано всі угоди)")
        self.load_md_deals()

    def on_md_car_select(self, _event=None):
        if self.md_mode_var.get() != "CAR":
            return
        sel = self.tree_md_cars.selection()
        if sel:
            car_id = self.tree_md_cars.item(sel[0])["values"][0]
            self.load_md_deals(filter_col="у.авто_id", filter_val=car_id)

    def on_md_client_select(self, _event=None):
        if self.md_mode_var.get() != "CLIENT":
            return
        sel = self.tree_md_clients.selection()
        if sel:
            cli_id = self.tree_md_clients.item(sel[0])["values"][0]
            self.load_md_deals(filter_col="у.клієнт_id", filter_val=cli_id)

    def load_md_deals(self, filter_col=None, filter_val=None):
        for i in self.tree_md_deals.get_children():
            self.tree_md_deals.delete(i)
        conn = get_connection()
        cur = conn.cursor()
        sql = """
            SELECT у.id, у.авто_id, а.марка_модель, у.клієнт_id, к.піб, у.дата_оформлення,
                   CASE у.оплачено WHEN 1 THEN 'Так' ELSE 'Ні' END
            FROM угоди_купівлі у
            JOIN автомобілі а ON у.авто_id = а.id
            JOIN клієнти к ON у.клієнт_id = к.id
        """
        params = ()
        if filter_col and filter_val is not None:
            sql += f" WHERE {filter_col} = ?"
            params = (filter_val,)
        sql += " ORDER BY у.id"
        for r in cur.execute(sql, params):
            self.tree_md_deals.insert("", tk.END, values=r)
        conn.close()

    def refresh_calculated_tables(self):
        for t in (self.tree_calc_cars, self.tree_calc_deals):
            for i in t.get_children():
                t.delete(i)

        current_year = 2026
        conn = get_connection()
        cur = conn.cursor()

        for r in cur.execute("SELECT id, марка_модель, рік, ціна FROM автомобілі ORDER BY id"):
            cid, model, year, price = r
            pricelist_calc = f"{model} — {price:.2f} $"
            age_calc = f"{current_year - year} р."
            self.tree_calc_cars.insert("", tk.END, values=(cid, model, year, f"{price:.2f}", pricelist_calc, age_calc))

        sql_deals = """
            SELECT у.id, а.марка_модель, к.піб, а.ціна
            FROM угоди_купівлі у
            JOIN автомобілі а ON у.авто_id = а.id
            JOIN клієнти к ON у.клієнт_id = к.id
            ORDER BY у.id
        """
        for d in cur.execute(sql_deals):
            did, model, pib, lookup_price = d
            commission = round(lookup_price * 0.05, 2)
            total = round(lookup_price + commission, 2)
            self.tree_calc_deals.insert("", tk.END, values=(did, model, pib, f"{lookup_price:.2f}", f"{commission:.2f}", f"{total:.2f}"))

        conn.close()

    # ВКЛАДКА 4: СОРТУВАННЯ ТА ФІЛЬТРАЦІЯ
    def build_tab4_sort_filter(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="4. Сортування та фільтрація")

        container = ttk.Frame(tab)
        container.pack(fill="both", expand=True, padx=10, pady=10)
        container.columnconfigure(0, weight=1)
        container.columnconfigure(1, weight=1)
        container.rowconfigure(1, weight=1)

        # Ліва колонка: Автомобілі
        car_ctrl = ttk.LabelFrame(container, text="Сортування та фільтрація: Автомобілі")
        car_ctrl.grid(row=0, column=0, sticky="ew", padx=(0, 6), pady=(0, 6))

        ttk.Label(car_ctrl, text="Поле сортування (IndexFieldNames):").grid(row=0, column=0, sticky="w", padx=8, pady=4)
        self.cb_sort_car = ttk.Combobox(
            car_ctrl,
            values=["(за замовчуванням)", "марка_модель", "рік", "паливо", "пробіг", "ціна"],
            state="readonly",
            width=22
        )
        self.cb_sort_car.current(0)
        self.cb_sort_car.grid(row=0, column=1, padx=6, pady=4)
        ttk.Button(car_ctrl, text="Сортувати", command=self.apply_cars_sort_filter).grid(row=0, column=2, padx=6, pady=4)

        ttk.Label(car_ctrl, text="Марка/модель (частина назви):").grid(row=1, column=0, sticky="w", padx=8, pady=4)
        self.car_filter_text = tk.StringVar()
        self.car_filter_text.trace_add("write", lambda *_: self.apply_cars_sort_filter())
        ttk.Entry(car_ctrl, textvariable=self.car_filter_text, width=25).grid(row=1, column=1, padx=6, pady=4)

        self.car_filter_active = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            car_ctrl,
            text="Увімкнути фільтрацію (Filtered)",
            variable=self.car_filter_active,
            command=self.apply_cars_sort_filter
        ).grid(row=2, column=0, columnspan=3, sticky="w", padx=8, pady=4)

        self.tree_sf_cars = ttk.Treeview(container, columns=("id", "model", "year", "fuel", "mileage", "price"), show="headings")
        for col, text, w in [("id", "Код", 45), ("model", "Марка і модель", 165), ("year", "Рік", 60), ("fuel", "Паливо", 80), ("mileage", "Пробіг", 70), ("price", "Ціна ($)", 85)]:
            self.tree_sf_cars.heading(col, text=text)
            self.tree_sf_cars.column(col, width=w)
        self.tree_sf_cars.grid(row=1, column=0, sticky="nsew", padx=(0, 6))

        # Права колонка: Угоди купівлі
        deal_ctrl = ttk.LabelFrame(container, text="Сортування та фільтрація за датою: Угоди_купівлі")
        deal_ctrl.grid(row=0, column=1, sticky="ew", padx=(6, 0), pady=(0, 6))

        ttk.Label(deal_ctrl, text="Поле сортування:").grid(row=0, column=0, sticky="w", padx=8, pady=4)
        self.cb_sort_deal = ttk.Combobox(
            deal_ctrl,
            values=["(за замовчуванням)", "дата_оформлення", "а.ціна", "у.оплачено"],
            state="readonly",
            width=22
        )
        self.cb_sort_deal.current(0)
        self.cb_sort_deal.grid(row=0, column=1, padx=6, pady=4)
        ttk.Button(deal_ctrl, text="Сортувати", command=self.apply_deals_sort_filter).grid(row=0, column=2, padx=6, pady=4)

        date_rng_frame = ttk.Frame(deal_ctrl)
        date_rng_frame.grid(row=1, column=0, columnspan=3, sticky="w", padx=8, pady=4)
        ttk.Label(date_rng_frame, text="З дати:").pack(side="left")
        self.date_from_var = tk.StringVar(value="2026-11-20")
        ttk.Entry(date_rng_frame, textvariable=self.date_from_var, width=12).pack(side="left", padx=4)
        ttk.Label(date_rng_frame, text="По дату:").pack(side="left")
        self.date_to_var = tk.StringVar(value="2026-12-06")
        ttk.Entry(date_rng_frame, textvariable=self.date_to_var, width=12).pack(side="left", padx=4)

        self.deal_filter_active = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            deal_ctrl,
            text="Увімкнути фільтрацію за діапазоном дат (Filtered)",
            variable=self.deal_filter_active,
            command=self.apply_deals_sort_filter
        ).grid(row=2, column=0, columnspan=3, sticky="w", padx=8, pady=4)

        self.tree_sf_deals = ttk.Treeview(container, columns=("id", "car", "cli", "price", "date", "paid"), show="headings")
        for col, text, w in [("id", "Код", 45), ("car", "Автомобіль", 150), ("cli", "Клієнт", 160), ("price", "Ціна ($)", 75), ("date", "Дата", 85), ("paid", "Оплачено", 65)]:
            self.tree_sf_deals.heading(col, text=text)
            self.tree_sf_deals.column(col, width=w)
        self.tree_sf_deals.grid(row=1, column=1, sticky="nsew", padx=(6, 0))

    def apply_cars_sort_filter(self):
        for i in self.tree_sf_cars.get_children():
            self.tree_sf_cars.delete(i)

        sql = "SELECT id, марка_модель, рік, паливо, пробіг, ціна FROM автомобілі"
        params = []
        if self.car_filter_active.get() and self.car_filter_text.get().strip():
            sql += " WHERE марка_модель LIKE ?"
            params.append(f"%{self.car_filter_text.get().strip()}%")

        sort_field = self.cb_sort_car.get()
        if sort_field and sort_field != "(за замовчуванням)":
            sql += f" ORDER BY {sort_field} ASC"
        else:
            sql += " ORDER BY id ASC"

        conn = get_connection()
        for r in conn.execute(sql, params):
            self.tree_sf_cars.insert("", tk.END, values=r)
        conn.close()

    def apply_deals_sort_filter(self):
        for i in self.tree_sf_deals.get_children():
            self.tree_sf_deals.delete(i)

        sql = """
            SELECT у.id, а.марка_модель, к.піб, а.ціна, у.дата_оформлення,
                   CASE у.оплачено WHEN 1 THEN 'Так' ELSE 'Ні' END
            FROM угоди_купівлі у
            JOIN автомобілі а ON у.авто_id = а.id
            JOIN клієнти к ON у.клієнт_id = к.id
        """
        params = []
        if self.deal_filter_active.get():
            sql += " WHERE у.дата_оформлення >= ? AND у.дата_оформлення <= ?"
            params.extend([self.date_from_var.get().strip(), self.date_to_var.get().strip()])

        sort_field = self.cb_sort_deal.get()
        if sort_field and sort_field != "(за замовчуванням)":
            sql += f" ORDER BY {sort_field} ASC"
        else:
            sql += " ORDER BY у.id ASC"

        conn = get_connection()
        for r in conn.execute(sql, params):
            self.tree_sf_deals.insert("", tk.END, values=r)
        conn.close()

    # ВКЛАДКА 5: ПОШУК ЗАПИСІВ МЕТОДАМИ LOCATE ТА LOOKUP
    def build_tab5_locate_lookup(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="5. Пошук (Locate / Lookup)")

        container = ttk.Frame(tab)
        container.pack(fill="both", expand=True, padx=10, pady=10)
        container.columnconfigure(0, weight=3)
        container.columnconfigure(1, weight=2)

        # Ліва сторона: таблиці
        left_tables = ttk.Frame(container)
        left_tables.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

        cli_box = ttk.LabelFrame(left_tables, text="Таблиця «Клієнти» (переміщення курсору Locate)")
        cli_box.pack(fill="both", expand=True, pady=(0, 6))
        self.tree_loc_clients = ttk.Treeview(cli_box, columns=("id", "pib", "phone", "city"), show="headings", height=8)
        for col, text, w in [("id", "Код", 45), ("pib", "ПІБ клієнта", 220), ("phone", "Телефон", 125), ("city", "Місто", 120)]:
            self.tree_loc_clients.heading(col, text=text)
            self.tree_loc_clients.column(col, width=w)
        self.tree_loc_clients.pack(fill="both", expand=True, padx=4, pady=4)

        deals_box = ttk.LabelFrame(left_tables, text="Підпорядкована таблиця «Угоди_купівлі»")
        deals_box.pack(fill="both", expand=True)
        self.tree_loc_deals = ttk.Treeview(deals_box, columns=("id", "car", "date", "cli_id", "cli"), show="headings", height=8)
        for col, text, w in [("id", "Код", 45), ("car", "Автомобіль", 170), ("date", "Дата", 95), ("cli_id", "Код кл.", 60), ("cli", "ПІБ клієнта", 180)]:
            self.tree_loc_deals.heading(col, text=text)
            self.tree_loc_deals.column(col, width=w)
        self.tree_loc_deals.pack(fill="both", expand=True, padx=4, pady=4)

        # Права сторона: Панелі пошуку
        right_panel = ttk.Frame(container)
        right_panel.grid(row=0, column=1, sticky="nsew")

        # 1. Locate по ПІБ
        loc1_box = ttk.LabelFrame(right_panel, text="1. Locate (loPartialKey + loCaseInsensitive)")
        loc1_box.pack(fill="x", pady=(0, 8))
        ttk.Label(loc1_box, text="Введіть ПІБ клієнта:").pack(anchor="w", padx=8, pady=(6, 2))
        self.loc_pib_var = tk.StringVar()
        self.loc_pib_var.trace_add("write", self.on_locate_pib_change)
        ttk.Entry(loc1_box, textvariable=self.loc_pib_var, width=32).pack(fill="x", padx=8, pady=4)

        self.loc_client_filter_flag = False
        ttk.Button(
            loc1_box,
            text="Відобразити / скинути угоди клієнта",
            command=self.toggle_located_client_deals
        ).pack(padx=8, pady=(4, 8))

        # 2. Locate по двох полях
        loc2_box = ttk.LabelFrame(right_panel, text="2. Точний Locate за двома полями (VarArrayOf)")
        loc2_box.pack(fill="x", pady=(0, 8))
        ttk.Label(loc2_box, text="Дата оформлення (РРРР-ММ-ДД):").pack(anchor="w", padx=8, pady=(6, 2))
        self.loc2_date_var = tk.StringVar(value="2026-11-21")
        ttk.Entry(loc2_box, textvariable=self.loc2_date_var, width=32).pack(fill="x", padx=8, pady=2)

        ttk.Label(loc2_box, text="Клієнт (Код та ПІБ):").pack(anchor="w", padx=8, pady=(6, 2))
        self.cb_loc2_client = ttk.Combobox(loc2_box, state="readonly", width=30)
        self.cb_loc2_client.pack(fill="x", padx=8, pady=2)

        ttk.Button(loc2_box, text="Пошук по двох полях", command=self.locate_two_fields).pack(padx=8, pady=8)

        # 3. Метод Lookup
        lkp_box = ttk.LabelFrame(right_panel, text="3. Метод Lookup (без переміщення курсору)")
        lkp_box.pack(fill="x")
        ttk.Label(lkp_box, text="Марка та модель:").pack(anchor="w", padx=8, pady=(6, 2))
        self.lkp_model_var = tk.StringVar(value="Ford Fusion")
        ttk.Entry(lkp_box, textvariable=self.lkp_model_var, width=32).pack(fill="x", padx=8, pady=2)

        ttk.Label(lkp_box, text="Тип палива:").pack(anchor="w", padx=8, pady=(6, 2))
        self.lkp_fuel_var = tk.StringVar(value="Бензин")
        ttk.Entry(lkp_box, textvariable=self.lkp_fuel_var, width=32).pack(fill="x", padx=8, pady=2)

        ttk.Button(lkp_box, text="Пошук Lookup", command=self.run_lookup_method).pack(padx=8, pady=6)
        ttk.Label(lkp_box, text="Результат пошуку:").pack(anchor="w", padx=8)
        self.lkp_result_var = tk.StringVar()
        ttk.Entry(lkp_box, textvariable=self.lkp_result_var, state="readonly", width=32).pack(fill="x", padx=8, pady=(2, 8))

    def refresh_locate_tab(self):
        for t in (self.tree_loc_clients, self.tree_loc_deals):
            for i in t.get_children():
                t.delete(i)

        conn = get_connection()
        cur = conn.cursor()
        combo_items = []
        for r in cur.execute("SELECT id, піб, телефон, місто FROM клієнти ORDER BY id"):
            self.tree_loc_clients.insert("", tk.END, iid=str(r[0]), values=r)
            combo_items.append(f"{r[0]:03d} {r[1]}")
        self.cb_loc2_client["values"] = combo_items
        if combo_items:
            self.cb_loc2_client.current(0)

        self.load_loc_deals()
        conn.close()

    def load_loc_deals(self, client_id=None):
        for i in self.tree_loc_deals.get_children():
            self.tree_loc_deals.delete(i)
        conn = get_connection()
        cur = conn.cursor()
        sql = """
            SELECT у.id, а.марка_модель, у.дата_оформлення, у.клієнт_id, к.піб
            FROM угоди_купівлі у
            JOIN автомобілі а ON у.авто_id = а.id
            JOIN клієнти к ON у.клієнт_id = к.id
        """
        params = ()
        if client_id is not None:
            sql += " WHERE у.клієнт_id = ?"
            params = (client_id,)
        sql += " ORDER BY у.id"
        for r in cur.execute(sql, params):
            self.tree_loc_deals.insert("", tk.END, iid=f"d_{r[0]}", values=r)
        conn.close()

    def on_locate_pib_change(self, *_args):
        query = self.loc_pib_var.get().strip().lower()
        if not query:
            return
        for iid in self.tree_loc_clients.get_children():
            vals = self.tree_loc_clients.item(iid)["values"]
            pib = str(vals[1]).lower()
            if query in pib:
                self.tree_loc_clients.selection_set(iid)
                self.tree_loc_clients.focus(iid)
                self.tree_loc_clients.see(iid)
                break

    def toggle_located_client_deals(self):
        sel = self.tree_loc_clients.selection()
        if not sel:
            return
        cli_id = int(sel[0])
        if not self.loc_client_filter_flag:
            self.load_loc_deals(client_id=cli_id)
            self.loc_client_filter_flag = True
        else:
            self.load_loc_deals(client_id=None)
            self.loc_client_filter_flag = False

    def locate_two_fields(self):
        self.loc_client_filter_flag = False
        self.load_loc_deals()
        target_date = self.loc2_date_var.get().strip()
        cb_text = self.cb_loc2_client.get()
        if not cb_text:
            return
        target_cli_id = int(cb_text.split()[0])

        for iid in self.tree_loc_deals.get_children():
            vals = self.tree_loc_deals.item(iid)["values"]
            if str(vals[2]) == target_date and int(vals[3]) == target_cli_id:
                self.tree_loc_deals.selection_set(iid)
                self.tree_loc_deals.focus(iid)
                self.tree_loc_deals.see(iid)
                return

        messagebox.showinfo("Результат пошуку", "Таких даних немає!")

    def run_lookup_method(self):
        model = self.lkp_model_var.get().strip()
        fuel = self.lkp_fuel_var.get().strip()
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, ціна FROM автомобілі WHERE марка_модель = ? AND паливо = ?", (model, fuel))
        row = cur.fetchone()
        conn.close()
        if row:
            self.lkp_result_var.set(f"Код_авто={row[0]}  Ціна={row[1]:.2f}$")
        else:
            self.lkp_result_var.set("Запис не знайдено (varNull)")

    # ВКЛАДКА 6: ВИКОРИСТАННЯ МОВИ SQL ТА АГРЕГАТНІ ФУНКЦІЇ
    def build_tab6_sql_queries(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="6. SQL-запити (ADOQuery)")

        top_area = ttk.Frame(tab)
        top_area.pack(fill="x", padx=10, pady=8)
        top_area.columnconfigure(0, weight=1)
        top_area.columnconfigure(1, weight=1)

        btns_box = ttk.LabelFrame(top_area, text="Типові SQL-запити та агрегатні функції")
        btns_box.grid(row=0, column=0, sticky="nsew", padx=(0, 6))

        queries = [
            ("Виконати запит №1: Усі автомобілі (SELECT *)",
             "SELECT id, марка_модель, рік, паливо, кпп, пробіг, ціна FROM автомобілі;"),
            ("Виконати запит №2: Угоди по авто ID = 1 (WHERE)",
             "SELECT * FROM угоди_купівлі WHERE авто_id = 1;"),
            ("Виконати запит №3: Логічні умови OR, AND та ORDER BY DESC",
             "SELECT id, марка_модель, паливо, ціна FROM автомобілі\nWHERE (паливо = 'Дизель' OR паливо = 'Гібрид') AND ціна < 25000\nORDER BY ціна DESC;"),
            ("Виконати запит №4: Агрегатні COUNT, MAX, AVG + GROUP BY",
             "SELECT паливо, COUNT(*) AS Кількість_авто, MAX(ціна) AS Макс_ціна, ROUND(AVG(ціна), 2) AS Середня_ціна\nFROM автомобілі\nGROUP BY паливо;"),
            ("Виконати запит №5: Сума покупок клієнтів (SUM + GROUP BY)",
             "SELECT к.id AS Код_клієнта, к.піб AS ПІБ, COUNT(у.id) AS Угод, SUM(а.ціна) AS Загальна_сума\nFROM угоди_купівлі у, клієнти к, автомобілі а\nWHERE у.клієнт_id = к.id AND у.авто_id = а.id\nGROUP BY к.id, к.піб;"),
            ("Виконати запит №6: Об'єднання з обчислюваним полем (AS)",
             "SELECT а.id, а.марка_модель, а.ціна AS Базова_ціна, ROUND(а.ціна * 1.05, 2) AS Ціна_з_оформленням, у.дата_оформлення\nFROM угоди_купівлі у, автомобілі а\nWHERE у.авто_id = а.id\nORDER BY а.id;")
        ]

        for idx, (btn_text, sql_str) in enumerate(queries):
            ttk.Button(
                btns_box,
                text=btn_text,
                command=lambda s=sql_str: self.load_and_run_sql(s)
            ).pack(fill="x", padx=8, pady=3)

        editor_box = ttk.LabelFrame(top_area, text="Редактор SQL-запиту (аналог Memo + ADOQuery.SQL)")
        editor_box.grid(row=0, column=1, sticky="nsew", padx=(6, 0))

        self.sql_memo = tk.Text(editor_box, height=10, font=("Consolas", 10), wrap="word")
        self.sql_memo.pack(fill="both", expand=True, padx=8, pady=6)
        self.sql_memo.insert("1.0", queries[0][1])

        ttk.Button(editor_box, text="Виконати запит із редактора", command=self.run_editor_sql).pack(pady=(0, 8))

        res_box = ttk.LabelFrame(tab, text="Таблиця результатів виконання SQL-запиту")
        res_box.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.tree_sql = ttk.Treeview(res_box, show="headings")
        self.tree_sql.pack(fill="both", expand=True, padx=6, pady=6)

    def load_and_run_sql(self, sql_text):
        self.sql_memo.delete("1.0", tk.END)
        self.sql_memo.insert("1.0", sql_text)
        self.run_editor_sql()

    def run_editor_sql(self):
        sql_text = self.sql_memo.get("1.0", tk.END).strip()
        if not sql_text:
            return
        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(sql_text)
            if cur.description:
                cols = [desc[0] for desc in cur.description]
                rows = cur.fetchall()
                self.tree_sql.delete(*self.tree_sql.get_children())
                self.tree_sql["columns"] = cols
                for col in cols:
                    self.tree_sql.heading(col, text=col)
                    self.tree_sql.column(col, width=140, anchor="w")
                for r in rows:
                    self.tree_sql.insert("", tk.END, values=r)
            else:
                conn.commit()
                messagebox.showinfo("SQL виконано", "Запит модифікації даних успішно виконано!")
                self.refresh_all_data()
            conn.close()
        except Exception as exc:
            messagebox.showerror("Помилка SQL-запиту", str(exc))


if __name__ == "__main__":
    init_db()
    app = AutoMatchLab14App()
    app.mainloop()