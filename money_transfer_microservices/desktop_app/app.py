import tkinter as tk
from tkinter import ttk, messagebox
import requests

ACCOUNTS_API = "http://127.0.0.1:5000/accounts"
TRANSFERS_API = "http://127.0.0.1:5001/transfers"


def center_window(window, width, height):
    window.update_idletasks()
    x = int((window.winfo_screenwidth() / 2) - (width / 2))
    y = int((window.winfo_screenheight() / 2) - (height / 2))
    window.geometry(f"{width}x{height}+{x}+{y}")


def api_error_message():
    messagebox.showerror(
        "خطأ",
        "تأكد أن خدمتي الحسابات والتحويلات تعملان"
    )


def get_accounts():
    response = requests.get(ACCOUNTS_API, timeout=5)
    return response.json()


def get_transfers():
    response = requests.get(TRANSFERS_API, timeout=5)
    return response.json()


def refresh_accounts_table():
    try:
        accounts = get_accounts()
        accounts_table.delete(*accounts_table.get_children())

        for number, account in accounts.items():
            accounts_table.insert(
                "",
                "end",
                values=(
                    f"{account['balance']:.2f}",
                    account["name"],
                    number
                )
            )
    except Exception:
        api_error_message()


def refresh_transactions_table():
    try:
        transfers = get_transfers()
        transactions_table.delete(*transactions_table.get_children())

        for transaction in transfers:
            transactions_table.insert(
                "",
                "end",
                values=(
                    transaction["date"],
                    f"{transaction['amount']:.2f}",
                    transaction["to_name"],
                    transaction["from_name"]
                )
            )
    except Exception:
        api_error_message()


def update_suggestions(event=None):
    try:
        from_text = from_entry.get().strip()
        to_text = to_entry.get().strip()

        from_response = requests.get(
            f"{ACCOUNTS_API}/search",
            params={"q": from_text},
            timeout=5
        )

        to_response = requests.get(
            f"{ACCOUNTS_API}/search",
            params={"q": to_text},
            timeout=5
        )

        from_entry["values"] = from_response.json()
        to_entry["values"] = to_response.json()

    except Exception:
        pass


def clear_fields():
    from_entry.delete(0, tk.END)
    to_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    update_suggestions()


def create_account_window():
    window = tk.Toplevel(root)
    window.title("إنشاء حساب جديد")
    window.configure(bg="#0f172a")
    center_window(window, 460, 360)
    window.resizable(False, False)
    window.transient(root)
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

    tk.Label(
        box,
        text="رقم الحساب",
        bg="#1e293b",
        fg="white",
        font=("Arial", 13, "bold")
    ).pack(anchor="e", padx=20, pady=(20, 5))

    number_entry = tk.Entry(box, font=("Arial", 13), justify="right")
    number_entry.pack(fill="x", padx=20)

    tk.Label(
        box,
        text="اسم الحساب",
        bg="#1e293b",
        fg="white",
        font=("Arial", 13, "bold")
    ).pack(anchor="e", padx=20, pady=(12, 5))

    name_entry = tk.Entry(box, font=("Arial", 13), justify="right")
    name_entry.pack(fill="x", padx=20)

    tk.Label(
        box,
        text="الرصيد الافتتاحي",
        bg="#1e293b",
        fg="white",
        font=("Arial", 13, "bold")
    ).pack(anchor="e", padx=20, pady=(12, 5))

    balance_entry = tk.Entry(box, font=("Arial", 13), justify="right")
    balance_entry.pack(fill="x", padx=20)

    def save_account():
        try:
            response = requests.post(
                ACCOUNTS_API,
                json={
                    "number": number_entry.get(),
                    "name": name_entry.get(),
                    "balance": balance_entry.get()
                },
                timeout=5
            )

            data = response.json()

            if not data.get("success"):
                messagebox.showwarning("تنبيه", data.get("message"))
                return

            refresh_accounts_table()
            update_suggestions()
            messagebox.showinfo("تم", data.get("message"))
            window.destroy()

        except Exception:
            api_error_message()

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


def open_transfer_confirm_window():
    try:
        response = requests.post(
            f"{TRANSFERS_API}/validate",
            json={
                "from_account": from_entry.get(),
                "to_account": to_entry.get(),
                "amount": amount_entry.get()
            },
            timeout=5
        )

        data = response.json()

        if not data.get("success"):
            messagebox.showwarning("تنبيه", data.get("message"))
            return

        details = data["details"]

    except Exception:
        api_error_message()
        return

    window = tk.Toplevel(root)
    window.title("تأكيد عملية التحويل")
    window.configure(bg="#0f172a")
    center_window(window, 460, 390)
    window.resizable(False, False)
    window.transient(root)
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
        try:
            response = requests.post(
                TRANSFERS_API,
                json={"details": details},
                timeout=5
            )

            data = response.json()

            if not data.get("success"):
                messagebox.showerror("خطأ", data.get("message"))
                return

            refresh_accounts_table()
            refresh_transactions_table()
            clear_fields()

            window.destroy()
            messagebox.showinfo("تم", data.get("message"))

        except Exception:
            api_error_message()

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


def menu_button(text, command, color="#2563eb", active="#1d4ed8"):
    return tk.Button(
        side_menu,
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


root = tk.Tk()
root.title("برنامج تحويل الأموال - Microservices")
root.configure(bg="#0f172a")
center_window(root, 1100, 700)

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

title = tk.Label(
    root,
    text="برنامج تحويل الأموال بين الحسابات",
    bg="#0f172a",
    fg="white",
    font=("Arial", 26, "bold")
)
title.pack(pady=18)

main_frame = tk.Frame(root, bg="#0f172a")
main_frame.pack(fill="both", expand=True, padx=25, pady=10)

side_menu = tk.Frame(main_frame, bg="#1e293b", width=235)
side_menu.pack(side="right", fill="y", padx=(15, 0))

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

from_entry = ttk.Combobox(form_frame, font=("Arial", 13), justify="right")
from_entry.grid(row=0, column=0, sticky="ew", padx=10, pady=8)
from_entry.bind("<KeyRelease>", update_suggestions)
from_entry.bind("<<ComboboxSelected>>", update_suggestions)

tk.Label(
    form_frame,
    text="إلى حساب",
    bg="#1e293b",
    fg="white",
    font=("Arial", 13, "bold")
).grid(row=1, column=1, sticky="e", pady=8)

to_entry = ttk.Combobox(form_frame, font=("Arial", 13), justify="right")
to_entry.grid(row=1, column=0, sticky="ew", padx=10, pady=8)
to_entry.bind("<KeyRelease>", update_suggestions)
to_entry.bind("<<ComboboxSelected>>", update_suggestions)

tk.Label(
    form_frame,
    text="المبلغ",
    bg="#1e293b",
    fg="white",
    font=("Arial", 13, "bold")
).grid(row=2, column=1, sticky="e", pady=8)

amount_entry = tk.Entry(form_frame, font=("Arial", 13), justify="right")
amount_entry.grid(row=2, column=0, sticky="ew", padx=10, pady=8)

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
accounts_table = ttk.Treeview(
    tables_frame,
    columns=accounts_columns,
    show="headings",
    height=6
)

accounts_table.heading("number", text="رقم الحساب")
accounts_table.heading("name", text="اسم الحساب")
accounts_table.heading("balance", text="الرصيد")

accounts_table.column("number", anchor="center")
accounts_table.column("name", anchor="center")
accounts_table.column("balance", anchor="center")

accounts_table.pack(fill="x", pady=(0, 15))

tk.Label(
    tables_frame,
    text="سجل عمليات التحويل",
    bg="#1e293b",
    fg="white",
    font=("Arial", 16, "bold")
).pack(anchor="e", pady=(0, 8))

transactions_columns = ("date", "amount", "to", "from")
transactions_table = ttk.Treeview(
    tables_frame,
    columns=transactions_columns,
    show="headings",
    height=8
)

transactions_table.heading("from", text="من حساب")
transactions_table.heading("to", text="إلى حساب")
transactions_table.heading("amount", text="المبلغ")
transactions_table.heading("date", text="التاريخ")

transactions_table.column("from", anchor="center")
transactions_table.column("to", anchor="center")
transactions_table.column("amount", anchor="center")
transactions_table.column("date", anchor="center")

transactions_table.pack(fill="both", expand=True)

tk.Label(
    side_menu,
    text="القائمة",
    bg="#1e293b",
    fg="white",
    font=("Arial", 20, "bold")
).pack(pady=20)

menu_button("إنشاء حساب جديد", create_account_window, "#16a34a", "#15803d").pack(fill="x", padx=15, pady=8)
menu_button("حفظ عملية التحويل", open_transfer_confirm_window).pack(fill="x", padx=15, pady=8)
menu_button("تحديث الحسابات", refresh_accounts_table).pack(fill="x", padx=15, pady=8)
menu_button("تحديث العمليات", refresh_transactions_table).pack(fill="x", padx=15, pady=8)
menu_button("مسح الحقول", clear_fields, "#475569", "#334155").pack(fill="x", padx=15, pady=8)
menu_button("خروج", root.destroy, "#dc2626", "#b91c1c").pack(fill="x", padx=15, pady=8)

info = tk.Label(
    side_menu,
    text="Microservices\naccounts_service : 5000\ntransfers_service : 5001",
    bg="#1e293b",
    fg="#cbd5e1",
    font=("Arial", 12),
    justify="center"
)
info.pack(pady=25)

footer = tk.Label(
    root,
    text="Microservices Python GUI",
    bg="#0f172a",
    fg="#94a3b8",
    font=("Arial", 10)
)
footer.pack(pady=8)

refresh_accounts_table()
refresh_transactions_table()
update_suggestions()

root.mainloop()