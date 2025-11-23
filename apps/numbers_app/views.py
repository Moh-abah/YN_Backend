from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Number
from .serializers import NumberSerializer
from .models import Number, NameEntry
from .serializers import NameEntrySerializer
from core.mixins import ApiResponseMixin, SearchMixin
from core.utils import normalize_phone
from core.validations import validate_phone


class SearchNumberView(APIView, ApiResponseMixin, SearchMixin):
    """
    طرق البحث:
    - /api/numbers/search/?number=777123456   -> نتيجة رقم محدد
    - /api/numbers/search/?name=محمد         -> كل الأرقام التي صُحِبَت باسم يحتوي محمد
    - /api/numbers/search/?q=777 أو q=محمد   -> بحث عام في الرقم والأسماء
    - pagination: ?limit=20&offset=0
    """
    def get(self, request):
        number = request.query_params.get('number')
        name = request.query_params.get('name')
        q = request.query_params.get('q')

        limit = int(request.query_params.get('limit') or 50)
        offset = int(request.query_params.get('offset') or 0)

        if number:
            phone_valid = validate_phone(number)
            if not phone_valid:
                return self.error("رقم الهاتف غير صحيح")

            phone_normalized = normalize_phone(phone_valid)
            try:
                number_obj = Number.objects.get(phone=phone_normalized)
                serializer = NumberSerializer(number_obj, context={'request': request})
                return self.success(serializer.data)
            except Number.DoesNotExist:
                return self.error("لم يتم العثور على بيانات لهذا الرقم", code=status.HTTP_404_NOT_FOUND)



        # بحث بالاسم أو q (اسم جزئي) أو q قد يكون رقم/اسم
        query = name or q
        if query:
            # نجد كل NameEntry التي تحتوي الاسم المطلوب
            entries = NameEntry.objects.filter(name__icontains=query)
            # نأخذ أرقام مميزة مرتبطة بهذه الإدخالات

            numbers_qs = Number.objects.filter(names__in=entries).distinct()
            total = numbers_qs.count()
            numbers = numbers_qs.order_by('-names__count')[offset:offset+limit]

            serializer = NumberSerializer(numbers, many=True, context={'request': request})
            return Response({
                "total": total,
                "count": len(serializer.data),
                "results": serializer.data
            }, status=status.HTTP_200_OK)

        return Response({"error": "أدخل 'number' للبحث بحسب الرقم أو 'name' / 'q' للبحث بالاسم."},
                        status=status.HTTP_400_BAD_REQUEST)



class AddNameToNumberView(APIView):
    def post(self, request):
        phone = request.data.get('phone')
        name = request.data.get('name')
        source = request.data.get('source', 'user')

        if not phone or not name:
            return Response({"error": "الرجاء إدخال phone و name"}, status=400)



        phone_valid = validate_phone(phone)
        if not phone_valid:
            return self.error("رقم الهاتف غير صحيح")
        


        
        phone_normalized = normalize_phone(phone_valid)


        number_obj, _ = Number.objects.get_or_create(phone=phone_normalized)
        # نحاول نبحث عن الاسم إذا مسجل مسبقاً
        name_entry, exists = NameEntry.objects.get_or_create(
            number=number_obj,
            name=name,
            defaults={"count": 1, "source": source}
        )

        if not exists:
            # الاسم موجود → نزيد العداد
            name_entry.count += 1
            name_entry.save()

        serializer = NameEntrySerializer(name_entry)
        return Response({
            "message": "تمت إضافة الاسم بنجاح",
            "data": serializer.data
        }, status=200)