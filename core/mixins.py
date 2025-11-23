from rest_framework.response import Response
from rest_framework import status

class ApiResponseMixin:
    """ردود API موحدة"""

    def success(self, data=None, message="تم بنجاح", code=status.HTTP_200_OK):
        return Response({
            "success": True,
            "message": message,
            "data": data
        }, status=code)

    def error(self, message="حدث خطأ", code=status.HTTP_400_BAD_REQUEST, details=None):
        return Response({
            "success": False,
            "message": message,
            "details": details
        }, status=code)


class SearchMixin:
    """فلترة عامة بالرقم أو الاسم"""

    def filter_number_or_name(self, queryset, keyword: str):
        keyword = keyword.strip()

        # بحث بالرقم
        if keyword.isdigit():
            return queryset.filter(phone__startswith=keyword)

        # بحث بالاسم
        return queryset.filter(names__name__icontains=keyword).distinct()
