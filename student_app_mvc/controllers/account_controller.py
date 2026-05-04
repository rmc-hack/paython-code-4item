from models.account_model import AccountModel
from views.account_view import AccountView


class AccountController:
    def __init__(self):
        self.model = AccountModel()
        self.view = AccountView(self)

    def create_account(self, number, name, balance_text):
        number = number.strip()
        name = name.strip()
        balance_text = balance_text.strip()

        if not number or not name or not balance_text:
            self.view.show_warning("تنبيه", "يرجى إدخال جميع بيانات الحساب")
            return False

        if self.model.account_exists(number):
            self.view.show_error("خطأ", "رقم الحساب موجود مسبقًا")
            return False

        try:
            balance = float(balance_text)
        except ValueError:
            self.view.show_error("خطأ", "الرصيد يجب أن يكون رقم")
            return False

        if balance < 0:
            self.view.show_warning("تنبيه", "الرصيد لا يمكن أن يكون أقل من صفر")
            return False

        self.model.add_account(number, name, balance)
        self.view.refresh_accounts_table(self.model.get_accounts())
        self.view.update_suggestions()
        self.view.show_info("تم", "تم إنشاء الحساب بنجاح")
        return True

    def get_suggestions(self, text):
        return self.model.get_suggestions(text)

    def validate_transfer(self, from_value, to_value, amount_text):
        from_value = from_value.strip()
        to_value = to_value.strip()
        amount_text = amount_text.strip()

        if not from_value or not to_value or not amount_text:
            self.view.show_warning("تنبيه", "يرجى إدخال جميع بيانات التحويل")
            return None

        from_account = self.model.find_account(from_value)
        to_account = self.model.find_account(to_value)

        if from_account is None:
            self.view.show_error("خطأ", "الحساب المحوّل منه غير موجود")
            return None

        if to_account is None:
            self.view.show_error("خطأ", "الحساب المحوّل إليه غير موجود")
            return None

        if from_account == to_account:
            self.view.show_warning("تنبيه", "لا يمكن التحويل إلى نفس الحساب")
            return None

        try:
            amount = float(amount_text)
        except ValueError:
            self.view.show_error("خطأ", "المبلغ يجب أن يكون رقم")
            return None

        if amount <= 0:
            self.view.show_warning("تنبيه", "المبلغ يجب أن يكون أكبر من صفر")
            return None

        accounts = self.model.get_accounts()

        if accounts[from_account]["balance"] < amount:
            self.view.show_error("خطأ", "الرصيد غير كافي لإتمام التحويل")
            return None

        return {
            "from_account": from_account,
            "from_name": accounts[from_account]["name"],
            "to_account": to_account,
            "to_name": accounts[to_account]["name"],
            "amount": amount,
            "after_balance": accounts[from_account]["balance"] - amount,
        }

    def execute_transfer(self, details):
        self.model.transfer(
            details["from_account"],
            details["to_account"],
            details["amount"]
        )

        self.view.refresh_accounts_table(self.model.get_accounts())
        self.view.refresh_transactions_table(self.model.get_transactions())
        self.view.clear_fields()
        self.view.show_info("تم", "تم حفظ وتنفيذ عملية التحويل بنجاح")

    def run(self):
        self.view.run()