#!/usr/bin/env python3
"""
Quotex OTC Data Fetcher - With Proxy Support
يستخدم Proxy للوصول إلى Quotex من Render
"""

import os
import time
import json
import cloudscraper
from datetime import datetime
from loguru import logger

# إعدادات
email = os.getenv("QUOTEX_EMAIL")
password = os.getenv("QUOTEX_PASSWORD")
proxy_url = os.getenv("PROXY_URL")  # مثال: http://user:pass@proxy.com:8080

# URLs
LOGIN_URL = "https://qxbroker.com/api/v1/cabinets/auth/login"
CANDLES_URL = "https://qxbroker.com/api/v1/trading-platform/candles"

# قائمة Proxies مجانية (احتياطية)
FREE_PROXIES = [
    "http://185.185.80.129:8080",
    "http://185.132.178.126:8080",
    "http://45.153.230.169:8080",
    "http://195.211.219.146:5555",
]


def get_scraper_with_proxy():
    """إنشاء scraper مع proxy"""
    
    # إذا في proxy محدد
    if proxy_url:
        logger.info(f"🌐 استخدام Proxy: {proxy_url}")
        proxies = {
            'http': proxy_url,
            'https': proxy_url
        }
        return cloudscraper.create_scraper(
            browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
        ), proxies
    
    # جرب proxies مجانية
    logger.info("🌐 جرب Proxies مجانية...")
    for proxy in FREE_PROXIES:
        try:
            logger.info(f"   جرب: {proxy}")
            scraper = cloudscraper.create_scraper(
                browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
            )
            proxies = {'http': proxy, 'https': proxy}
            
            # اختبار سريع
            response = scraper.get("https://qxbroker.com", proxies=proxies, timeout=10)
            if response.status_code == 200:
                logger.success(f"   ✅ يشتغل!")
                return scraper, proxies
            else:
                logger.warning(f"   ❌ ما يشتغل")
        except:
            logger.warning(f"   ❌ فشل")
            continue
    
    # بدون proxy
    logger.warning("⚠️ ما لقينا proxy شغال، نجرب بدون...")
    return cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    ), None


def login():
    """تسجيل الدخول والحصول على Token"""
    logger.info("🔐 جاري تسجيل الدخول...")
    
    try:
        scraper, proxies = get_scraper_with_proxy()
        
        response = scraper.post(
            LOGIN_URL,
            json={
                "email": email,
                "password": password
            },
            headers={
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "application/json",
                "Origin": "https://qxbroker.com",
                "Referer": "https://qxbroker.com/"
            },
            proxies=proxies,
            timeout=30
        )
        
        logger.info(f"📡 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            # محاولة قراءة JSON
            try:
                data = response.json()
                token = data.get("token") or data.get("access_token") or data.get("data", {}).get("token")
                
                if token:
                    logger.success("✅ تم تسجيل الدخول بنجاح!")
                    return token, scraper, proxies
                else:
                    logger.error(f"❌ لم نجد Token في الرد")
                    logger.info(f"الرد: {response.text[:500]}")
                    return None, None, None
            except:
                logger.error(f"❌ الرد مو JSON")
                logger.info(f"الرد: {response.text[:500]}")
                return None, None, None
        else:
            logger.error(f"❌ فشل تسجيل الدخول: {response.status_code}")
            logger.error(f"الرد: {response.text[:500]}")
            return None, None, None
            
    except Exception as e:
        logger.error(f"❌ خطأ في تسجيل الدخول: {e}")
        import traceback
        logger.error(traceback.format_exc())
        return None, None, None


def get_candles(scraper, proxies, token, asset="EURUSD_otc", count=10):
    """جلب الشموع"""
    logger.info(f"📊 جلب {count} شمعة من {asset}...")
    
    try:
        # حساب الوقت
        end_time = int(time.time())
        start_time = end_time - (count * 60)
        
        response = scraper.get(
            CANDLES_URL,
            params={
                "asset": asset,
                "period": 60,
                "from": start_time,
                "to": end_time
            },
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "application/json"
            },
            proxies=proxies,
            timeout=30
        )
        
        logger.info(f"📡 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            try:
                candles = response.json()
                
                if candles and len(candles) > 0:
                    logger.success(f"✅ تم جلب {len(candles)} شمعة!")
                    return candles
                else:
                    logger.warning("⚠️ لم يتم جلب أي بيانات")
                    logger.info(f"الرد: {response.text[:200]}")
                    return None
            except:
                logger.error("❌ الرد مو JSON")
                logger.info(f"الرد: {response.text[:500]}")
                return None
        else:
            logger.error(f"❌ فشل جلب البيانات: {response.status_code}")
            logger.error(f"الرد: {response.text[:500]}")
            return None
            
    except Exception as e:
        logger.error(f"❌ خطأ في جلب البيانات: {e}")
        import traceback
        logger.error(traceback.format_exc())
        return None


def display_candles(candles):
    """عرض الشموع"""
    logger.info("\n📈 آخر 5 شموع:")
    
    for i, candle in enumerate(candles[-5:], 1):
        timestamp = candle.get("time") or candle.get("timestamp") or candle.get("from", 0)
        open_price = candle.get("open", 0)
        high_price = candle.get("high") or candle.get("max", 0)
        low_price = candle.get("low") or candle.get("min", 0)
        close_price = candle.get("close", 0)
        
        time_str = datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        
        logger.info(f"""
  شمعة #{i}:
    - الوقت: {time_str}
    - الافتتاح: {open_price:.5f}
    - الأعلى: {high_price:.5f}
    - الأدنى: {low_price:.5f}
    - الإغلاق: {close_price:.5f}
        """)


def test_quotex():
    """اختبار كامل"""
    logger.info("="*60)
    logger.info("🚀 Quotex OTC Data Fetcher - Proxy Version")
    logger.info("="*60 + "\n")
    
    if not email or not password:
        logger.error("❌ المعلومات غير موجودة!")
        logger.error("أضف QUOTEX_EMAIL و QUOTEX_PASSWORD في Environment Variables")
        return False
    
    # تسجيل الدخول
    token, scraper, proxies = login()
    if not token:
        logger.error("💡 نصيحة: أضف PROXY_URL في Environment Variables")
        logger.info("   مثال: http://user:pass@proxy.com:8080")
        return False
    
    # جلب البيانات
    candles = get_candles(scraper, proxies, token, "EURUSD_otc", 10)
    if not candles:
        return False
    
    # عرض البيانات
    display_candles(candles)
    
    logger.success("\n✅ الاختبار نجح بالكامل!")
    logger.info(f"📊 تم جلب {len(candles)} شمعة من EURUSD_otc")
    logger.info(f"⏰ الوقت: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    return True


def main():
    """البرنامج الرئيسي - يعمل باستمرار"""
    
    logger.info("💡 للحصول على أفضل نتائج:")
    logger.info("   أضف PROXY_URL في Environment Variables")
    logger.info("   يمكنك شراء proxy عراقي من:")
    logger.info("   - https://proxy-seller.com")
    logger.info("   - https://proxys.io")
    logger.info("   - https://smartproxy.com\n")
    
    # اختبار أولي
    success = test_quotex()
    
    if not success:
        logger.error("\n❌ الاختبار فشل!")
        logger.info("⏳ سنحاول مرة أخرى بعد دقيقة...")
    
    # الاستمرار في العمل
    logger.info("\n♻️ البوت سيعيد الاختبار كل 5 دقائق...")
    logger.info("(للحفاظ على الخدمة نشطة على Render)\n")
    
    cycle = 1
    
    while True:
        try:
            time.sleep(300)  # 5 دقائق
            
            cycle += 1
            logger.info("\n" + "="*60)
            logger.info(f"🔄 دورة #{cycle} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info("="*60 + "\n")
            
            test_quotex()
            
        except KeyboardInterrupt:
            logger.info("\n⛔ تم إيقاف البوت")
            break
        except Exception as e:
            logger.error(f"\n❌ خطأ غير متوقع: {e}")
            logger.info("⏳ سنحاول مرة أخرى بعد دقيقة...")
            time.sleep(60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("\n👋 وداعاً!")
