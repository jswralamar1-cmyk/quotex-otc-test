# Quotex OTC Data Fetcher - Test

مشروع اختبار لجلب بيانات سوق OTC من منصة Quotex.

## 🎯 الهدف

اختبار إمكانية جلب بيانات الشموع من Quotex OTC بشكل آلي.

## 📋 المتطلبات

- Python 3.11+
- Playwright
- WebSockets

## 🚀 التشغيل على Render

### الخطوة 1: رفع على GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

### الخطوة 2: Deploy على Render

1. اذهب إلى [Render Dashboard](https://dashboard.render.com)
2. اضغط **"New +"** → **"Background Worker"**
3. اختر **"Build and deploy from a Git repository"**
4. اختر الـ repository
5. أضف Environment Variables:
   - `QUOTEX_EMAIL`: بريدك الإلكتروني
   - `QUOTEX_PASSWORD`: كلمة المرور
6. اضغط **"Create Background Worker"**

## ✅ النتيجة المتوقعة

```
============================================================
🚀 Quotex OTC Data Fetcher - Test
============================================================

🔐 جاري تسجيل الدخول إلى Quotex...
✅ تم الحصول على SSID: A8i6rBIfrfrfUYD9B...

📊 جاري جلب 10 شمعة من EURUSD_otc...
  شمعة 1: O=1.08365 C=1.08370
  شمعة 2: O=1.08370 C=1.08368
  ...

✅ تم جلب 10 شمعة بنجاح!

📈 ملخص:
  - الأصل: EURUSD_otc
  - عدد الشموع: 10
  - الوقت: 2026-02-16 01:30:00

============================================================
✅ انتهى الاختبار!
============================================================
```

## 📝 ملاحظات

- هذا مشروع **اختبار فقط**
- بعد التأكد من نجاحه، سيتم دمجه مع البوت الأصلي
- Quotex API غير رسمي - قد يتوقف في أي وقت

## 🔒 الأمان

- لا تشارك `QUOTEX_EMAIL` و `QUOTEX_PASSWORD` مع أحد
- استخدم Environment Variables في Render
- لا ترفع المعلومات على GitHub

## 📞 الدعم

إذا واجهت مشاكل، تحقق من:
1. Environment Variables مضافة صحيحة
2. Render Logs للأخطاء
3. حساب Quotex يعمل بشكل صحيح
