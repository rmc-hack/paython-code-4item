from datetime import datetime
from data import add_account, get_accounts, add_transaction, get_transactions


def make_account_key(account_number, account_name):
    return f"{account_number} - {account_name}"


def get_account_suggestions(text=""):
    accounts = get_accounts()
    text = text.strip()

    suggestions = [
        make_account_key(number, account["name"])
        for number, account in accounts.items()
    ]

    return [
        item for item in suggestions
        if text == "" or text in item
    ]


def find_account(value):
    accounts = get_accounts()
    value = value.strip()

    if value in accounts:
        return value

    if " - " in value:
        number = value.split(" - ")[0].strip()
        if number in accounts:
            return number

    for number, account in accounts.items():
        if value == account["name"]:
            return number

    return None


def create_account(number, name, balance_text):
    number = number.strip()
    name = name.strip()
    balance_text = balance_text.strip()

    if not number or not name or not balance_text:
        return False, "يرجى إدخال جميع بيانات الحساب"

    if number in get_accounts():
        return False, "رقم الحساب موجود مسبقًا"

    try:
        balance = float(balance_text)
    except ValueError:
        return False, "الرصيد يجب أن يكون رقم"

    if balance < 0:
        return False, "الرصيد لا يمكن أن يكون أقل من صفر"

    add_account(number, name, balance)
    return True, "تم إنشاء الحساب بنجاح"


def validate_transfer(from_value, to_value, amount_text):
    accounts = get_accounts()

    from_account = find_account(from_value)
    to_account = find_account(to_value)

    if not from_value.strip() or not to_value.strip() or not amount_text.strip():
        return False, "يرجى إدخال جميع بيانات التحويل", None

    if from_account is None:
        return False, "الحساب المحوّل منه غير موجود", None

    if to_account is None:
        return False, "الحساب المحوّل إليه غير موجود", None

    if from_account == to_account:
        return False, "لا يمكن التحويل إلى نفس الحساب", None

    try:
        amount = float(amount_text)
    except ValueError:
        return False, "المبلغ يجب أن يكون رقم", None

    if amount <= 0:
        return False, "المبلغ يجب أن يكون أكبر من صفر", None

    if accounts[from_account]["balance"] < amount:
        return False, "الرصيد غير كافي لإتمام التحويل", None

    details = {
        "from_account": from_account,
        "from_name": accounts[from_account]["name"],
        "to_account": to_account,
        "to_name": accounts[to_account]["name"],
        "amount": amount,
        "after_balance": accounts[from_account]["balance"] - amount,
    }

    return True, "البيانات صحيحة", details


def execute_transfer(details):
    accounts = get_accounts()

    from_account = details["from_account"]
    to_account = details["to_account"]
    amount = details["amount"]

    accounts[from_account]["balance"] -= amount
    accounts[to_account]["balance"] += amount

    add_transaction({
        "from": from_account,
        "from_name": accounts[from_account]["name"],
        "to": to_account,
        "to_name": accounts[to_account]["name"],
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })

    return True, "تم حفظ وتنفيذ عملية التحويل بنجاح"


def list_accounts():
    return get_accounts()


def list_transactions():
    return get_transactions()