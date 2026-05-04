# 💰 Python Financial Systems - 4 Architectures

مشروع يوضح بناء نفس النظام (تحويل أموال) باستخدام 4 طرق مختلفة:

## 📦 الأنظمة

### 1. Spaghetti
كود في ملف واحد - بسيط وسريع

### 2. Three Layers
- presentation
- business
- data

### 3. MVC
- Model
- View
- Controller

### 4. Microservices
- accounts_service
- transfers_service
- desktop_app

---

## 🚀 التشغيل

### Microservices

```bash
cd money_transfer_microservices/accounts_service
python app.py

cd money_transfer_microservices/transfers_service
python app.py

cd money_transfer_microservices/desktop_app
python app.py
