import tkinter as tk
from tkinter import ttk, messagebox


class AccountView:
    def __init__(self, controller):
        self.controller = controller

        self.root = tk.Tk()
        self.root.title("برنامج تحويل الأموال - MVC")
        self.root.configure(bg="#0f172a")

        self.center_window(self.root, 1100, 700)
        self.setup_style()
        self.build_ui()

    def center_window(self, window, width, height):
        window.update_idletasks()
        x = int((window.winfo_screenwidth() / 2) - (width / 2))
        y = int((window.winfo_screenheight() / 2) - (height / 2))
        window.geometry(f"{width}x{height}+{x}+{y}")

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#1e293b",
            foreground="white",
            rowheight=35,
            fieldbackground="#1e293b",
            font=("Arial", 12)
        )

        style.configure(
            "Treeview.Heading",
            background="#2563eb",
            foreground="white",
            font=("Arial", 12, "bold")
        )

    def build_ui(self):
        title = tk.Label(
            self.root,
            text="برنامج تحويل الأموال بين الحسابات",
            bg="#0f172a",
            fg="white",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=18)

        main_frame = tk.Frame(self.root, bg="#0f172a")
        main_frame.pack(fill="both", expand=True, padx=25, pady=10)

        self.side_menu = tk.Frame(main_frame, bg="#1e293b", width=235)
        self.side_menu.pack(side="right", fill="y", padx=(15, 0))

        content = tk.Frame(main_frame, bg="#1e293b")
        content.pack(side="left", fill="both", expand=True)

        form_frame = tk.Frame(content, bg="#1e293b")
        form_frame.pack(fill="x", padx=25, pady=20)

        tk.Label(
            form_frame,
            text="من حساب",
            bg="#1e293b",
            fg="white",
            font=("Arial", 13, "bold")
        ).grid(row=0, column=1, sticky="e", pady=8)

        self.from_entry = ttk.Combobox(form_frame, font=("Arial", 13), justify="right")
        self.from_entry.grid(row=0, column=0, sticky="ew", padx=10, pady=8)

        tk.Label(
            form_frame,
            text="إلى حساب",
            bg="#1e293b",
            fg="white",
            font=("Arial", 13, "bold")
        ).grid(row=1, column=1, sticky="e", pady=8)

        self.to_entry = ttk.Combobox(form_frame, font=("Arial", 13), justify="right")
        self.to_entry.grid(row=1, column=0, sticky="ew", padx=10, pady=8)

        tk.Label(
            form_frame,
            text="المبلغ",
            bg="#1e293b",
            fg="white",
            font=("Arial", 13, "bold")
        ).grid(row=2, column=1, sticky="e", pady=8)

        self.amount_entry = tk.Entry(form_frame, font=("Arial", 13), justify="right")
        self.amount_entry.grid(row=2, column=0, sticky="ew", padx=10, pady=8)

        form_frame.columnconfigure(0, weight=1)

        tables_frame = tk.Frame(content, bg="#1e293b")
        tables_frame.pack(fill="both", expand=True, padx=25, pady=10)

        tk.Label(
            tables_frame,
            text="الحسابات",
            bg="#1e293b",
            fg="white",
            font=("Arial", 16, "bold")
        ).pack(anchor="e", pady=(0, 8))

        accounts_columns = ("balance", "name", "number")
        self.accounts_table = ttk.Treeview(
            tables_frame,
            columns=accounts_columns,
            show="headings",
            height=6
        )

        self.accounts_table.heading("number", text="رقم الحساب")
        self.accounts_table.heading("name", text="اسم الحساب")
        self.accounts_table.heading("balance", text="الرصيد")

        self.accounts_table.column("number", anchor="center")
        self.accounts_table.column("name", anchor="center")
        self.accounts_table.column("balance", anchor="center")

        self.accounts_table.pack(fill="x", pady=(0, 15))

        tk.Label(
            tables_frame,
            text="سجل عمليات التحويل",
            bg="#1e293b",
            fg="white",
            font=("Arial", 16, "bold")
        ).pack(anchor="e", pady=(0, 8))

        transactions_columns = ("date", "amount", "to", "from")
        self.transactions_table = ttk.Treeview(
            tables_frame,
            columns=transactions_columns,
            show="headings",
            height=8
        )

        self.transactions_table.heading("from", text="من حساب")
        self.transactions_table.heading("to", text="إلى حساب")
        self.transactions_table.heading("amount", text="المبلغ")
        self.transactions_table.heading("date", text="التاريخ")

        self.transactions_table.column("from", anchor="center")
        self.transactions_table.column("to", anchor="center")
        self.transactions_table.column("amount", anchor="center")
        self.transactions_table.column("date", anchor="center")

        self.transactions_table.pack(fill="both", expand=True)

        self.from_entry.bind("<KeyRelease>", self.update_suggestions)
        self.to_entry.bind("<KeyRelease>", self.update_suggestions)
        self.from_entry.bind("<<ComboboxSelected>>", self.update_suggestions)
        self.to_entry.bind("<<ComboboxSelected>>", self.update_suggestions)

        tk.Label(
            self.side_menu,
            text="القائمة",
            bg="#1e293b",
            fg="white",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        self.menu_button(
            "إنشاء حساب جديد",
            self.open_create_account_window,
            "#16a34a",
            "#15803d"
        ).pack(fill="x", padx=15, pady=8)

        self.menu_button(
            "حفظ عملية التحويل",
            self.open_transfer_confirm_window
        ).pack(fill="x", padx=15, pady=8)

        self.menu_button(
            "تحديث الحسابات",
            lambda: self.refresh_accounts_table(self.controller.model.get_accounts())
        ).pack(fill="x", padx=15, pady=8)

        self.menu_button(
            "مسح الحقول",
            self.clear_fields,
            "#475569",
            "#334155"
        ).pack(fill="x", padx=15, pady=8)

        self.menu_button(
            "خروج",
            self.root.destroy,
            "#dc2626",
            "#b91c1c"
        ).pack(fill="x", padx=15, pady=8)

        info = tk.Label(
            self.side_menu,
            text="ابدأ بإنشاء حسابين\nثم اكتب اسم الحساب أو رقمه\nوسيظهر الاقتراح تلقائيًا",
            bg="#1e293b",
            fg="#cbd5e1",
            font=("Arial", 12),
            justify="center"
        )
        info.pack(pady=25)

        footer = tk.Label(
            self.root,
            text="MVC Python GUI",
            bg="#0f172a",
            fg="#94a3b8",
            font=("Arial", 10)
        )
        footer.pack(pady=8)

    def menu_button(self, text, command, color="#2563eb", active="#1d4ed8"):
        return tk.Button(
            self.side_menu,
            text=text,
            command=command,
            bg=color,
            fg="white",
            activebackground=active,
            activeforeground="white",
            font=("Arial", 13, "bold"),
            relief="flat",
            cursor="hand2",
            height=2
        )

    def update_suggestions(self, event=None):
        self.from_entry["values"] = self.controller.get_suggestions(self.from_entry.get())
        self.to_entry["values"] = self.controller.get_suggestions(self.to_entry.get())

    def refresh_accounts_table(self, accounts):
        self.accounts_table.delete(*self.accounts_table.get_children())

        for number, account in accounts.items():
            self.accounts_table.insert(
                "",
                "end",
                values=(
                    f"{account['balance']:.2f}",
                    account["name"],
                    number
                )
            )

    def refresh_transactions_table(self, transactions):
        self.transactions_table.delete(*self.transactions_table.get_children())

        for transaction in transactions:
            self.transactions_table.insert(
                "",
                "end",
                values=(
                    transaction["date"],
                    f"{transaction['amount']:.2f}",
                    transaction["to_name"],
                    transaction["from_name"]
                )
            )

    def clear_fields(self):
        self.from_entry.delete(0, tk.END)
        self.to_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.update_suggestions()

    def open_create_account_window(self):
        window = tk.Toplevel(self.root)
        window.title("إنشاء حساب جديد")
        window.configure(bg="#0f172a")
        self.center_window(window, 460, 360)
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="إنشاء حساب جديد",
            bg="#0f172a",
            fg="white",
            font=("Arial", 22, "bold")
        ).pack(pady=18)

        box = tk.Frame(window, bg="#1e293b")
        box.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        tk.Label(box, text="رقم الحساب", bg="#1e293b", fg="white",
                 font=("Arial", 13, "bold")).pack(anchor="e", padx=20, pady=(20, 5))

        number_entry = tk.Entry(box, font=("Arial", 13), justify="right")
        number_entry.pack(fill="x", padx=20)

        tk.Label(box, text="اسم الحساب", bg="#1e293b", fg="white",
                 font=("Arial", 13, "bold")).pack(anchor="e", padx=20, pady=(12, 5))

        name_entry = tk.Entry(box, font=("Arial", 13), justify="right")
        name_entry.pack(fill="x", padx=20)

        tk.Label(box, text="الرصيد الافتتاحي", bg="#1e293b", fg="white",
                 font=("Arial", 13, "bold")).pack(anchor="e", padx=20, pady=(12, 5))

        balance_entry = tk.Entry(box, font=("Arial", 13), justify="right")
        balance_entry.pack(fill="x", padx=20)

        def save_account():
            success = self.controller.create_account(
                number_entry.get(),
                name_entry.get(),
                balance_entry.get()
            )

            if success:
                window.destroy()

        buttons = tk.Frame(box, bg="#1e293b")
        buttons.pack(fill="x", padx=20, pady=20)

        tk.Button(
            buttons,
            text="حفظ الحساب",
            command=save_account,
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            font=("Arial", 13, "bold"),
            relief="flat",
            cursor="hand2",
            height=2
        ).pack(side="right", fill="x", expand=True, padx=(0, 5))

        tk.Button(
            buttons,
            text="إلغاء",
            command=window.destroy,
            bg="#475569",
            fg="white",
            activebackground="#334155",
            activeforeground="white",
            font=("Arial", 13, "bold"),
            relief="flat",
            cursor="hand2",
            height=2
        ).pack(side="left", fill="x", expand=True, padx=(5, 0))

    def open_transfer_confirm_window(self):
        details = self.controller.validate_transfer(
            self.from_entry.get(),
            self.to_entry.get(),
            self.amount_entry.get()
        )

        if details is None:
            return

        window = tk.Toplevel(self.root)
        window.title("تأكيد عملية التحويل")
        window.configure(bg="#0f172a")
        self.center_window(window, 460, 390)
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="تأكيد عملية التحويل",
            bg="#0f172a",
            fg="white",
            font=("Arial", 22, "bold")
        ).pack(pady=18)

        box = tk.Frame(window, bg="#1e293b")
        box.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        rows = [
            ("من حساب", f"{details['from_account']} - {details['from_name']}"),
            ("إلى حساب", f"{details['to_account']} - {details['to_name']}"),
            ("المبلغ", f"{details['amount']:.2f}"),
            ("الرصيد بعد التحويل", f"{details['after_balance']:.2f}"),
        ]

        for label, value in rows:
            row = tk.Frame(box, bg="#1e293b")
            row.pack(fill="x", padx=20, pady=8)

            tk.Label(
                row,
                text=label,
                bg="#1e293b",
                fg="#94a3b8",
                font=("Arial", 12, "bold")
            ).pack(side="right")

            tk.Label(
                row,
                text=value,
                bg="#1e293b",
                fg="white",
                font=("Arial", 12)
            ).pack(side="left")

        def confirm_transfer():
            self.controller.execute_transfer(details)
            window.destroy()

        buttons = tk.Frame(box, bg="#1e293b")
        buttons.pack(fill="x", padx=20, pady=18)

        tk.Button(
            buttons,
            text="حفظ وتنفيذ التحويل",
            command=confirm_transfer,
            bg="#16a34a",
            fg="white",
            activebackground="#15803d",
            activeforeground="white",
            font=("Arial", 13, "bold"),
            relief="flat",
            cursor="hand2",
            height=2
        ).pack(side="right", fill="x", expand=True, padx=(0, 5))

        tk.Button(
            buttons,
            text="إلغاء",
            command=window.destroy,
            bg="#dc2626",
            fg="white",
            activebackground="#b91c1c",
            activeforeground="white",
            font=("Arial", 13, "bold"),
            relief="flat",
            cursor="hand2",
            height=2
        ).pack(side="left", fill="x", expand=True, padx=(5, 0))

    def show_info(self, title, message):
        messagebox.showinfo(title, message)

    def show_warning(self, title, message):
        messagebox.showwarning(title, message)

    def show_error(self, title, message):
        messagebox.showerror(title, message)

    def run(self):
        self.update_suggestions()
        self.root.mainloop()