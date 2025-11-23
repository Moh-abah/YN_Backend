from rest_framework import generics, status
from rest_framework.response import Response
from .models import Report
from .serializers import ReportCreateSerializer, ReportSerializer
from numbers_app.models import Number



from rest_framework.views import APIView
from .models import Report
from numbers_app.models import Number
from core.mixins import ApiResponseMixin
from core.utils import normalize_phone
from core.validations import validate_phone


class CreateReportView(APIView, ApiResponseMixin):
    """
    إنشاء تقرير أو بلاغ مرتبط برقم هاتف
    """
  
    def post(self, request):
        phone = request.data.get('phone')
        description = request.data.get('description', '')

        if not phone:
            return self.error("الرجاء إدخال رقم الهاتف")

        # التحقق من صحة الرقم
        phone_valid = validate_phone(phone)
        if not phone_valid:
            return self.error("رقم الهاتف غير صالح")

        # توحيد الرقم قبل التخزين
        phone_normalized = normalize_phone(phone_valid)

        # البحث عن الرقم في قاعدة البيانات
        try:
            number_obj = Number.objects.get(phone=phone_normalized)
        except Number.DoesNotExist:
            return self.error("رقم الهاتف غير موجود في قاعدة البيانات")

        # إنشاء التقرير
        report = Report.objects.create(
            number=number_obj,
            user=request.user,
            description=description
        )

        return self.success({
            "id": report.id,
            "number": report.number.phone,
            "description": report.description,
            "created_at": report.created_at
        }, "تم إنشاء التقرير بنجاح")


class ListReportsView(generics.ListAPIView):
    serializer_class = ReportSerializer
    queryset = Report.objects.order_by('-created_at')
