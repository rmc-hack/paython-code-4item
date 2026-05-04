from datetime import datetime


class AccountModel:
    def __init__(self):
        self.accounts = {}
        self.transactions = []

    def add_account(self, number, name, balance):
        self.accounts[number] = {
            "name": name,
            "balance": balance,
        }

    def account_exists(self, number):
        return number in self.accounts

    def get_accounts(self):
        return self.accounts

    def get_transactions(self):
        return self.transactions

    def find_account(self, value):
        value = value.strip()

        if value in self.accounts:
            return value

        if " - " in value:
            number = value.split(" - ")[0].strip()
            if number in self.accounts:
                return number

        for number, account in self.accounts.items():
            if value == account["name"]:
                return number

        return None

    def make_account_key(self, number):
        return f"{number} - {self.accounts[number]['name']}"

    def get_suggestions(self, text=""):
        text = text.strip()

        suggestions = [
            self.make_account_key(number)
            for number in self.accounts
        ]

        return [
            item for item in suggestions
            if text == "" or text in item
        ]

    def transfer(self, from_account, to_account, amount):
        self.accounts[from_account]["balance"] -= amount
        self.accounts[to_account]["balance"] += amount

        self.transactions.append({
            "from": from_account,
            "from_name": self.accounts[from_account]["name"],
            "to": to_account,
            "to_name": self.accounts[to_account]["name"],
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })