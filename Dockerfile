# 1. استخدام نسخة بايثون خفيفة جداً (~50 ميجا فقط)
FROM python:3.11-alpine

# 2. إنشاء مجلد للعمل داخل الحاوية
WORKDIR /app

# 3. نسخ ملف المكتبات وتثبيتها بدون حفظ ملفات مؤقتة
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. نسخ بقية كود المشروع إلى داخل الحاوية
COPY . .

# 5. فتح المنفذ 5000 داخل الحاوية وتشغيل التطبيق
EXPOSE 5000
CMD ["python", "app.py"]