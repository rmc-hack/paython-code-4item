# 💰 Python Financial Systems - 4 Architectures

مشروع يوضح بناء نفس النظام (تحويل أموال) باستخدام 4 طرق مختلفة:

## 📦 الأنظمة

### 1. Spaghetti
app.py

🔎 الوصف:
- كل الكود في ملف واحد
- لا يوجد فصل بين الواجهة والمنطق والبيانات

⚙️ طريقة العمل:
- كل العمليات (إنشاء حساب + تحويل + عرض) تتم داخل نفس الملف مباشرة

❌ العيوب:
- غير منظم
- صعب التعديل
- لا يصلح للمشاريع الكبيرة

---

### 2. Three Layers
- presentation
- business
- data

🔎 الوصف:
- تقسيم البرنامج إلى ثلاث طبقات

⚙️ طريقة العمل:
- presentation → الواجهة
- business → منطق البرنامج
- data → تخزين البيانات

✅ المميزات:
- تنظيم أفضل
- سهل التعديل والتطوير

---

### 3. MVC
- Model
- View
- Controller

🔎 الوصف:
- فصل كامل بين البيانات والواجهة والتحكم

⚙️ طريقة العمل:
- Model → البيانات
- View → الواجهة
- Controller → التحكم وربط النظام

✅ المميزات:
- احترافي
- مناسب للتطبيقات الكبيرة
- نفس فكرة Laravel / Django

---

### 4. Microservices
- accounts_service
- transfers_service
- desktop_app

🔎 الوصف:
- تقسيم النظام إلى خدمات مستقلة (APIs)

⚙️ طريقة العمل:
- accounts_service → إدارة الحسابات
- transfers_service → تنفيذ التحويلات
- desktop_app → واجهة المستخدم

✅ المميزات:
- قابل للتوسع
- نفس أنظمة الشركات الكبيرة

❌ العيوب:
- معقد
- يحتاج تشغيل أكثر من خدمة
## 🚀 التشغيل

---
### Spaghetti 

```bash
cd PYTHON
python app.py
```
### Three Layers

```bash
cd PYTHON/money_transfer_three_layers
python app.py
```
### MVC

```bash
cd PYTHON/money_transfer_mvc
python app.py
```

### Microservices

```bash
cd PYTHON/money_transfer_microservices/accounts_service
python app.py

cd PYTHON/money_transfer_microservices/transfers_service
python app.py

cd PYTHON/money_transfer_microservices/desktop_app
python app.py
