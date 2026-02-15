# استخدام صورة Playwright الرسمية (تحتوي على كل شيء جاهز)
FROM mcr.microsoft.com/playwright/python:v1.41.0-jammy

# تعيين مجلد العمل
WORKDIR /app

# نسخ ملفات المشروع
COPY requirements.txt .

# تثبيت المكتبات Python
RUN pip install --no-cache-dir -r requirements.txt

# نسخ الكود
COPY main.py .
COPY main_continuous.py .

# تشغيل البرنامج (النسخة المستمرة)
CMD ["python", "main_continuous.py"]
