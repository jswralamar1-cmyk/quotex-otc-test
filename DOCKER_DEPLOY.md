# 🐳 دليل النشر باستخدام Docker على Render

## ✅ المميزات:
- ✔️ يحل مشكلة صلاحيات Playwright
- ✔️ Python 3.11 مضمون
- ✔️ يعمل باستمرار بدون توقف
- ✔️ إعادة الاختبار كل 5 دقائق

---

## 📋 الخطوات:

### 1️⃣ **إنشاء Web Service جديد في Render**

1. اذهب إلى: https://dashboard.render.com/
2. اضغط **"New +"** → **"Web Service"**
3. اختر **"Build and deploy from a Git repository"**
4. اضغط **"Next"**

---

### 2️⃣ **ربط المستودع**

1. اختر: `jswralamar1-cmyk/quotex-otc-test`
2. اضغط **"Connect"**

---

### 3️⃣ **الإعدادات:**

| الحقل | القيمة |
|------|--------|
| **Name** | `quotex-otc-test` |
| **Region** | `Oregon (US West)` أو أقرب منطقة |
| **Branch** | `main` |
| **Runtime** | `Docker` ⚠️ **مهم جداً!** |
| **Instance Type** | `Free` |

---

### 4️⃣ **Environment Variables:**

أضف المتغيرات التالية:

| Key | Value |
|-----|-------|
| `QUOTEX_EMAIL` | `swrmohammed14@gmail.com` |
| `QUOTEX_PASSWORD` | `Apple@@123` |

---

### 5️⃣ **إنشاء الخدمة:**

1. اضغط **"Create Web Service"**
2. انتظر 5-10 دقائق للبناء

---

## 📊 **ماذا سيحدث:**

### **أثناء البناء:**
```
==> Building Docker image...
==> Installing dependencies...
==> Installing Playwright Chromium...
==> Build successful!
```

### **بعد التشغيل:**
```
🚀 Quotex OTC Data Fetcher - Continuous Mode
============================================================

🔄 اختبار جديد - 2026-02-16 01:51:23
============================================================

🔐 جاري تسجيل الدخول إلى Quotex...
✅ تم الحصول على SSID: abc123xyz...

📊 جاري جلب 10 شمعة من EURUSD_otc...
  شمعة 1: O=1.04523 C=1.04528
  شمعة 2: O=1.04528 C=1.04531
  ...

✅ تم جلب 10 شمعة بنجاح!

♻️ البوت سيعيد الاختبار كل 5 دقائق...
```

---

## 🔍 **مراقبة الـ Logs:**

1. في صفحة الخدمة، اضغط **"Logs"**
2. شاهد البيانات مباشرة

---

## ⚠️ **ملاحظات مهمة:**

### **Free Plan:**
- ✅ يعمل 24/7
- ⚠️ ينام بعد 15 دقيقة من عدم النشاط
- 💡 لمنع النوم: استخدم خدمة Ping (مثل UptimeRobot)

### **إذا فشل:**
- تحقق من Logs
- تأكد من Runtime = **Docker**
- تأكد من Environment Variables صحيحة

---

## 🎯 **الخطوة التالية:**

**بعد نجاح الاختبار:**
- ✅ ندمج الكود في البوت الرئيسي (Alhot)
- ✅ نضيف Quotex كمصدر بيانات بديل
- ✅ نختبر مع المخططات الاحترافية

---

## 🆘 **المساعدة:**

إذا واجهت مشاكل:
1. أرسل screenshot من Logs
2. أرسل screenshot من Settings
3. سأساعدك فوراً! 🚀
