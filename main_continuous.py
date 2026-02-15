#!/usr/bin/env python3
"""
Quotex OTC Data Fetcher - Continuous Test
يجلب بيانات السوق OTC من Quotex ويعمل باستمرار
"""

import asyncio
import os
import sys
from datetime import datetime
import json
import time

# استيراد المكتبات
try:
    from playwright.async_api import async_playwright
    import websockets
except ImportError:
    print("❌ المكتبات غير مثبتة! شغّل: pip install -r requirements.txt")
    sys.exit(1)


class QuotexOTCFetcher:
    """جالب بيانات Quotex OTC"""
    
    def __init__(self, email: str, password: str):
        self.email = email
        self.password = password
        self.ssid = None
        
    async def login_and_get_ssid(self):
        """تسجيل الدخول والحصول على SSID"""
        print("🔐 جاري تسجيل الدخول إلى Quotex...")
        
        async with async_playwright() as p:
            # فتح المتصفح
            browser = await p.chromium.launch(
                headless=True,
                args=['--no-sandbox', '--disable-setuid-sandbox']
            )
            context = await browser.new_context()
            page = await context.new_page()
            
            try:
                # الذهاب لصفحة تسجيل الدخول
                await page.goto("https://qxbroker.com/en/sign-in/", timeout=30000)
                await page.wait_for_load_state("networkidle", timeout=30000)
                
                # تسجيل الدخول
                await page.fill('input[type="email"]', self.email)
                await page.fill('input[type="password"]', self.password)
                await page.click('button[type="submit"]')
                
                # انتظار تسجيل الدخول
                await page.wait_for_timeout(5000)
                
                # جلب cookies
                cookies = await context.cookies()
                
                # البحث عن SSID
                for cookie in cookies:
                    if cookie['name'] == 'ssid':
                        self.ssid = cookie['value']
                        print(f"✅ تم الحصول على SSID: {self.ssid[:20]}...")
                        break
                
                if not self.ssid:
                    print("❌ فشل الحصول على SSID")
                    return False
                    
            except Exception as e:
                print(f"❌ خطأ في تسجيل الدخول: {e}")
                return False
            finally:
                await browser.close()
                
        return True
        
    async def fetch_candles(self, asset="EURUSD_otc", count=10):
        """جلب الشموع من Quotex"""
        if not self.ssid:
            print("❌ لا يوجد SSID! سجل دخول أولاً")
            return None
            
        print(f"📊 جاري جلب {count} شمعة من {asset}...")
        
        try:
            # الاتصال بـ WebSocket
            uri = "wss://ws.qxbroker.com/socket.io/?EIO=3&transport=websocket"
            
            async with websockets.connect(uri) as websocket:
                # إرسال SSID
                auth_msg = json.dumps({
                    "action": "auth",
                    "ssid": self.ssid
                })
                await websocket.send(auth_msg)
                
                # الاشتراك في الشموع
                subscribe_msg = json.dumps({
                    "action": "subscribe",
                    "asset": asset,
                    "timeframe": 60
                })
                await websocket.send(subscribe_msg)
                
                # جلب البيانات
                candles = []
                for i in range(count):
                    response = await websocket.recv()
                    data = json.loads(response)
                    
                    if 'candle' in data:
                        candle = data['candle']
                        candles.append(candle)
                        print(f"  شمعة {i+1}: O={candle.get('open', 0):.5f} C={candle.get('close', 0):.5f}")
                        
                return candles
                
        except Exception as e:
            print(f"❌ خطأ في جلب البيانات: {e}")
            return None


async def test_cycle():
    """دورة اختبار واحدة"""
    print("="*60)
    print(f"🔄 اختبار جديد - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60 + "\n")
    
    # جلب المعلومات من Environment Variables
    email = os.getenv("QUOTEX_EMAIL")
    password = os.getenv("QUOTEX_PASSWORD")
    
    if not email or not password:
        print("❌ المعلومات غير موجودة!")
        print("أضف QUOTEX_EMAIL و QUOTEX_PASSWORD في Environment Variables")
        return False
        
    # إنشاء الجالب
    fetcher = QuotexOTCFetcher(email, password)
    
    # تسجيل الدخول
    success = await fetcher.login_and_get_ssid()
    if not success:
        print("❌ فشل تسجيل الدخول!")
        return False
        
    # جلب البيانات
    print()
    candles = await fetcher.fetch_candles("EURUSD_otc", 10)
    
    if candles:
        print(f"\n✅ تم جلب {len(candles)} شمعة بنجاح!")
        print("\n📈 ملخص:")
        print(f"  - الأصل: EURUSD_otc")
        print(f"  - عدد الشموع: {len(candles)}")
        print(f"  - الوقت: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        return True
    else:
        print("\n❌ فشل جلب البيانات!")
        return False


async def main():
    """الدالة الرئيسية - تعمل باستمرار"""
    print("="*60)
    print("🚀 Quotex OTC Data Fetcher - Continuous Mode")
    print("="*60 + "\n")
    
    # اختبار أولي
    success = await test_cycle()
    
    if success:
        print("\n✅ الاختبار الأولي نجح!")
    else:
        print("\n⚠️ الاختبار الأولي فشل، سنحاول مرة أخرى...")
    
    # الاستمرار في العمل
    print("\n♻️ البوت سيعيد الاختبار كل 5 دقائق...")
    print("(اضغط Ctrl+C لإيقاف البوت)\n")
    
    cycle_count = 1
    
    while True:
        try:
            # انتظار 5 دقائق
            await asyncio.sleep(300)
            
            cycle_count += 1
            print(f"\n\n{'='*60}")
            print(f"🔄 دورة #{cycle_count}")
            print(f"{'='*60}\n")
            
            # تشغيل دورة جديدة
            await test_cycle()
            
        except KeyboardInterrupt:
            print("\n\n⛔ تم إيقاف البوت بواسطة المستخدم")
            break
        except Exception as e:
            print(f"\n❌ خطأ غير متوقع: {e}")
            print("⏳ سنحاول مرة أخرى بعد دقيقة...")
            await asyncio.sleep(60)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 وداعاً!")
