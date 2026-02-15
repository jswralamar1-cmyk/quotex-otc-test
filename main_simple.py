#!/usr/bin/env python3
"""
Quotex OTC Data Fetcher - Simple Version
يستخدم مكتبة api-quotex للاتصال المباشر
"""

import os
import asyncio
from datetime import datetime
from api_quotex import AsyncQuotexClient
from loguru import logger

# إعدادات تسجيل الدخول
email = os.getenv("QUOTEX_EMAIL")
password = os.getenv("QUOTEX_PASSWORD")


async def test_quotex():
    """اختبار الاتصال بـ Quotex وجلب البيانات"""
    
    logger.info("="*60)
    logger.info("🚀 Quotex OTC Data Fetcher - Test")
    logger.info("="*60)
    
    if not email or not password:
        logger.error("❌ المعلومات غير موجودة!")
        logger.error("أضف QUOTEX_EMAIL و QUOTEX_PASSWORD في Environment Variables")
        return False
    
    try:
        # إنشاء اتصال
        logger.info("🔐 جاري تسجيل الدخول...")
        
        async with AsyncQuotexClient(email=email, password=password) as client:
            # تسجيل الدخول تلقائي عند استخدام async with
            logger.success("✅ تم تسجيل الدخول بنجاح!")
            
            # الحصول على معلومات الحساب
            try:
                balance = await client.get_balance()
                logger.info(f"💰 الرصيد: ${balance.amount}")
            except Exception as e:
                logger.warning(f"⚠️ لم نستطع جلب الرصيد: {e}")
            
            # جلب بيانات الشموع
            asset = "EURUSD_otc"
            logger.info(f"📊 جلب بيانات {asset}...")
            
            # جلب آخر 10 شموع (60 ثانية = 1 دقيقة)
            candles = await client.get_candles(asset=asset, period=60, count=10)
            
            if candles and len(candles) > 0:
                logger.success(f"✅ تم جلب {len(candles)} شمعة!")
                
                # عرض آخر 5 شموع
                logger.info("\n📈 آخر 5 شموع:")
                for i, candle in enumerate(candles[-5:], 1):
                    logger.info(f"""
  شمعة #{i}:
    - الوقت: {datetime.fromtimestamp(candle.timestamp).strftime('%Y-%m-%d %H:%M:%S')}
    - الافتتاح: {candle.open:.5f}
    - الأعلى: {candle.high:.5f}
    - الأدنى: {candle.low:.5f}
    - الإغلاق: {candle.close:.5f}
                    """)
                
                logger.success("\n✅ الاختبار نجح بالكامل!")
                return True
            else:
                logger.warning("⚠️ لم يتم جلب أي بيانات")
                return False
        
    except Exception as e:
        logger.error(f"❌ خطأ: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        return False


async def main():
    """البرنامج الرئيسي - يعمل باستمرار"""
    
    # اختبار أولي
    success = await test_quotex()
    
    if not success:
        logger.error("\n❌ الاختبار فشل! راجع الأخطاء أعلاه")
        logger.info("⏳ سنحاول مرة أخرى بعد دقيقة...")
    
    # الاستمرار في العمل (لمنع إيقاف Container)
    logger.info("\n♻️ البوت سيعيد الاختبار كل 5 دقائق...")
    logger.info("(للحفاظ على الخدمة نشطة)\n")
    
    cycle = 1
    
    while True:
        await asyncio.sleep(300)  # 5 دقائق
        
        cycle += 1
        logger.info("\n" + "="*60)
        logger.info(f"🔄 دورة #{cycle} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        logger.info("="*60)
        
        await test_quotex()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("\n⛔ تم إيقاف البوت")
    except Exception as e:
        logger.error(f"\n❌ خطأ غير متوقع: {e}")
