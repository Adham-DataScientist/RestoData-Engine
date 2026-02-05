# 🍔 Restaurant Sales Intelligence & Automation System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Library-Pandas-orange.svg)
![Matplotlib](https://img.shields.io/badge/Library-Matplotlib-green.svg)

## 📝 وصف المشروع
هذا المشروع هو عبارة عن **نظام ذكاء أعمال (Business Intelligence)** متكامل لتحليل مبيعات المطاعم. يقوم النظام بأتمتة عملية سحب البيانات، تنظيفها، وتحويلها إلى رؤى بصرية (Visual Insights) تساعد أصحاب القرار على زيادة الأرباح وفهم سلوك المستهلك.

---

## ⚙️ ميكانيكية العمل (The Engine)
يعمل النظام من خلال ثلاث مراحل أساسية:
1. **ETL Pipeline:** مراقبة مجلد `Input` وسحب الملفات (CSV/Excel) فور وصولها.
2. **Data Processing:** تنظيف التواريخ، حساب إجمالي المبيعات لكل طلب، وفصل البيانات زمنياً.
3. **Archiving:** نقل الملفات المعالجة إلى مجلد `Archive` لضمان تنظيم المستودع.



---

## 📊 النتائج والتحليلات (Business Insights)

### 1. تحليل المنتجات (Product Performance)
كشف التحليل أن **البرجر** هو المنتج القائد للسوق بفارق شاسع عن باقي الأصناف، مما يشير إلى قوة العلامة التجارية في هذا المنتج تحديداً.

![Product Sales](Charts/products_sales.png)

### 2. الأنماط الزمنية (Time-Series Analysis)
أظهرت البيانات نمطاً غير متوقع؛ حيث تفوقت مبيعات **يوم الأربعاء** على أيام عطلة نهاية الأسبوع، مما يفتح فرصاً لعمل حملات تسويقية مخصصة لمنتصف الأسبوع.

![Daily Sales](Charts/daily_sales.png)

### 3. التوزع الجغرافي (Geographic Distribution)
تعتبر مدينة **لشبونة** هي المنفذ الأعلى بيعاً، بينما يحتاج فرع **باريس** إلى استراتيجية جديدة لرفع مستوى المبيعات.

![City Sales](Charts/city_sales.png)

---

## 🛠️ تقنيات المشروع
* **Pandas:** لمعالجة الجداول الضخمة والعمليات الحسابية.
* **Matplotlib:** لتوليد الرسوم البيانية الإحصائية.
* **Shutil & OS:** لأتمتة حركة الملفات وإدارة المجلدات.
* **Tkinter:** لتوفير واجهة مستخدم سهلة لاختيار الملفات.

---

## 🚀 كيف تبدأ؟
1. قم بعمل `Clone` للمستودع.
2. ضع ملفات البيانات الخاصة بك في مجلد `Input`.
3. قم بتشغيل الملف الرئيسي:
   ```bash
   python main.py