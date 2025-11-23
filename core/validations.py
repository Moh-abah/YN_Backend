import re

YEMEN_PHONE_REGEX = r'^(7[0-9]{8})$'
INTL_PHONE_REGEX = r'^\+?(\d{6,15})$'

def validate_phone(phone: str):
    """
    يتحقق من صحة رقم الهاتف.
    يقبل:
    - رقم يمني (7XXXXXXXX)
    - رقم دولي (+9677XXXXXXX أو +XXXXXXXXXXX)
    """
    phone = phone.strip()

    # رقم يمني
    if re.match(YEMEN_PHONE_REGEX, phone):
        return phone

    # رقم دولي
    if re.match(INTL_PHONE_REGEX, phone):
        return phone

    return None
