from flask import Flask, request, jsonify
from datetime import datetime
import requests

app = Flask(__name__)

ACCOUNTS_API = "http://127.0.0.1:5000/accounts"

transactions = []


def find_account(value):
    value = str(value).strip()

    accounts_response = requests.get(ACCOUNTS_API)
    accounts = accounts_response.json()

    if value in accounts:
        return value, accounts

    if " - " in value:
        number = value.split(" - ")[0].strip()
        if number in accounts:
            return number, accounts

    for number, account in accounts.items():
        if value == account["name"]:
            return number, accounts

    return None, accounts


@app.route("/transfers/validate", methods=["POST"])
def validate_transfer():
    data = request.get_json()

    from_value = str(data.get("from_account", "")).strip()
    to_value = str(data.get("to_account", "")).strip()
    amount_text = str(data.get("amount", "")).strip()

    if not from_value or not to_value or not amount_text:
        return jsonify({
            "success": False,
            "message": "يرجى إدخال جميع بيانات التحويل"
        }), 400

    from_account, accounts = find_account(from_value)
    to_account, accounts = find_account(to_value)

    if from_account is None:
        return jsonify({
            "success": False,
            "message": "الحساب المحوّل منه غير موجود"
        }), 400

    if to_account is None:
        return jsonify({
            "success": False,
            "message": "الحساب المحوّل إليه غير موجود"
        }), 400

    if from_account == to_account:
        return jsonify({
            "success": False,
            "message": "لا يمكن التحويل إلى نفس الحساب"
        }), 400

    try:
        amount = float(amount_text)
    except ValueError:
        return jsonify({
            "success": False,
            "message": "المبلغ يجب أن يكون رقم"
        }), 400

    if amount <= 0:
        return jsonify({
            "success": False,
            "message": "المبلغ يجب أن يكون أكبر من صفر"
        }), 400

    if accounts[from_account]["balance"] < amount:
        return jsonify({
            "success": False,
            "message": "الرصيد غير كافي لإتمام التحويل"
        }), 400

    details = {
        "from_account": from_account,
        "from_name": accounts[from_account]["name"],
        "to_account": to_account,
        "to_name": accounts[to_account]["name"],
        "amount": amount,
        "after_balance": accounts[from_account]["balance"] - amount
    }

    return jsonify({
        "success": True,
        "message": "البيانات صحيحة",
        "details": details
    })


@app.route("/transfers", methods=["POST"])
def execute_transfer():
    data = request.get_json()
    details = data.get("details", {})

    from_account = details.get("from_account")
    to_account = details.get("to_account")
    amount = float(details.get("amount", 0))

    accounts_response = requests.get(ACCOUNTS_API)
    accounts = accounts_response.json()

    if from_account not in accounts or to_account not in accounts:
        return jsonify({
            "success": False,
            "message": "أحد الحسابات غير موجود"
        }), 400

    if accounts[from_account]["balance"] < amount:
        return jsonify({
            "success": False,
            "message": "الرصيد غير كافي"
        }), 400

    new_from_balance = accounts[from_account]["balance"] - amount
    new_to_balance = accounts[to_account]["balance"] + amount

    requests.put(f"{ACCOUNTS_API}/{from_account}/balance", json={
        "balance": new_from_balance
    })

    requests.put(f"{ACCOUNTS_API}/{to_account}/balance", json={
        "balance": new_to_balance
    })

    transactions.append({
        "from": from_account,
        "from_name": accounts[from_account]["name"],
        "to": to_account,
        "to_name": accounts[to_account]["name"],
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    return jsonify({
        "success": True,
        "message": "تم حفظ وتنفيذ عملية التحويل بنجاح"
    })


@app.route("/transfers", methods=["GET"])
def get_transfers():
    return jsonify(transactions)


if __name__ == "__main__":
    app.run(port=5001, debug=True)