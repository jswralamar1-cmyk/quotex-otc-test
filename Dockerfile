# استخدام Python 3.11 الرسمي
FROM python:3.11-slim

# تعيين مجلد العمل
WORKDIR /app

# نسخ ملفات المشروع
COPY requirements.txt .

# تثبيت المكتبات
RUN pip install --no-cache-dir -r requirements.txt

# نسخ الكود
COPY main_with_proxy.py .

# تشغيل البرنامج
CMD ["python", "-u", "main_with_proxy.py"]
