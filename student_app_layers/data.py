accounts = {}
transactions = []


def add_account(number, name, balance):
    accounts[number] = {
        "name": name,
        "balance": balance,
    }


def get_accounts():
    return accounts


def add_transaction(transaction):
    transactions.append(transaction)


def get_transactions():
    return transactions