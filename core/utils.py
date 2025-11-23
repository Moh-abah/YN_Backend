from datetime import datetime

def normalize_phone(phone: str):
    """
    توحيد صيغة الرقم قبل التخزين:
    - إزالة المسافات
    - إزالة الشرط الطويلة
    - إزالة +967 إذا ظهرت تكرار
    """
    if not phone:
        return None

    phone = phone.strip().replace(" ", "").replace("-", "")

    # تحويل 00967XXXXXXXX إلى 7XXXXXXXX
    if phone.startswith("00967") and len(phone) == 13:
        return phone[5:]

    # تحويل +967XXXXXXXX إلى 7XXXXXXXX
    if phone.startswith("+967") and len(phone) == 12:
        return phone[4:]

    # تحويل 967XXXXXXXX إلى 7XXXXXXXX
    if phone.startswith("967") and len(phone) == 11:
        return phone[3:]

    # ترك الرقم كما هو إن كان 7XXXXXXXX
    return phone


def current_timestamp():
    """إرجاع وقت النظام الحالي مع فورمات موحد"""
    return datetime.utcnow().isoformat()


def trim_text(text: str, max_length: int = 50):
    """اختصار النص الطويل"""
    if not text:
        return text
    return text if len(text) <= max_length else text[:max_length] + "..."
