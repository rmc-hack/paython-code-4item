from flask import Flask, request, jsonify

app = Flask(__name__)

accounts = {}


@app.route("/accounts", methods=["POST"])
def create_account():
    data = request.get_json()

    number = str(data.get("number", "")).strip()
    name = str(data.get("name", "")).strip()
    balance_text = str(data.get("balance", "")).strip()

    if not number or not name or not balance_text:
        return jsonify({
            "success": False,
            "message": "يرجى إدخال جميع بيانات الحساب"
        }), 400

    if number in accounts:
        return jsonify({
            "success": False,
            "message": "رقم الحساب موجود مسبقًا"
        }), 400

    try:
        balance = float(balance_text)
    except ValueError:
        return jsonify({
            "success": False,
            "message": "الرصيد يجب أن يكون رقم"
        }), 400

    if balance < 0:
        return jsonify({
            "success": False,
            "message": "الرصيد لا يمكن أن يكون أقل من صفر"
        }), 400

    accounts[number] = {
        "name": name,
        "balance": balance
    }

    return jsonify({
        "success": True,
        "message": "تم إنشاء الحساب بنجاح"
    })


@app.route("/accounts", methods=["GET"])
def get_accounts():
    return jsonify(accounts)


@app.route("/accounts/<number>", methods=["GET"])
def get_account(number):
    if number not in accounts:
        return jsonify({
            "success": False,
            "message": "الحساب غير موجود"
        }), 404

    return jsonify({
        "success": True,
        "number": number,
        "account": accounts[number]
    })


@app.route("/accounts/<number>/balance", methods=["PUT"])
def update_balance(number):
    if number not in accounts:
        return jsonify({
            "success": False,
            "message": "الحساب غير موجود"
        }), 404

    data = request.get_json()

    try:
        new_balance = float(data.get("balance"))
    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "الرصيد الجديد غير صحيح"
        }), 400

    if new_balance < 0:
        return jsonify({
            "success": False,
            "message": "الرصيد لا يمكن أن يكون أقل من صفر"
        }), 400

    accounts[number]["balance"] = new_balance

    return jsonify({
        "success": True,
        "message": "تم تحديث الرصيد"
    })


@app.route("/accounts/search", methods=["GET"])
def search_accounts():
    text = request.args.get("q", "").strip()

    result = []

    for number, account in accounts.items():
        item = f"{number} - {account['name']}"
        if text == "" or text in item:
            result.append(item)

    return jsonify(result)


if __name__ == "__main__":
    app.run(port=5000, debug=True)