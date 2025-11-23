from rest_framework import generics
from .models import OptOutRequest
from .serializers import OptOutRequestSerializer

from core.mixins import ApiResponseMixin
from core.utils import normalize_phone
from core.validations import validate_phone
from rest_framework.views import APIView


class AddOptOutView(APIView, ApiResponseMixin):
    """
    إضافة رقم للهروب من الرسائل أو الخدمات (OptOut)
    """


    def post(self, request):
        phone = request.data.get('phone')
        reason = request.data.get('reason', '')

        if not phone:
            return self.error("أدخل رقم الهاتف")

        # التحقق من صحة الرقم
        phone_valid = validate_phone(phone)
        if not phone_valid:
            return self.error("رقم الهاتف غير صالح")

        # توحيد الرقم قبل التخزين
        phone_normalized = normalize_phone(phone_valid)

        # حفظ طلب OptOut
        optout_obj, created = OptOutRequest.objects.get_or_create(
            phone=phone_normalized,
            defaults={'user': request.user, 'reason': reason}
        )

        if not created:
            return self.error("هذا الرقم مسجل مسبقًا في قائمة OptOut")

        return self.success({
            "id": optout_obj.id,
            "phone": optout_obj.phone,
            "reason": optout_obj.reason
        }, "تمت إضافة الرقم بنجاح لقائمة OptOut")



class CreateOptOutView(generics.CreateAPIView):
    queryset = OptOutRequest.objects.all()
    serializer_class = OptOutRequestSerializer

class ListOptOutView(generics.ListAPIView):
    queryset = OptOutRequest.objects.order_by('-created_at')
    serializer_class = OptOutRequestSerializer
