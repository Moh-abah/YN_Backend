import csv
import io
from datetime import datetime
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.utils import timezone
from .models import ImportJob
from numbers_app.models import Number, NameEntry


from core.mixins import ApiResponseMixin
from core.utils import normalize_phone
from core.validations import validate_phone


class CSVImportView(APIView, ApiResponseMixin):
    """
    POST multipart/form-data with field 'file' (CSV).
    CSV expected columns: phone,name,count (count optional)
    Endpoint protected by IsAdminUser by default.
    """


    def post(self, request):
        csv_file = request.FILES.get('file')
        if not csv_file:
            return Response({"error": "أرسل ملف CSV باسم الحقل 'file'."}, status=status.HTTP_400_BAD_REQUEST)

        # create ImportJob record
        job = ImportJob.objects.create(
            uploaded_by = request.user if request.user.is_authenticated else None,
            filename = csv_file.name,
            original_filename = csv_file.name,
            status = 'processing',
            started_at = timezone.now()
        )

        created_numbers = 0
        created_names = 0
        updated_names = 0
        errors = []

        try:
            data = csv_file.read().decode('utf-8')
            io_string = io.StringIO(data)
            reader = csv.DictReader(io_string)

            for idx, row in enumerate(reader, start=1):
                phone = (row.get('phone') or row.get('phone_number') or '').strip()
                name = (row.get('name') or '').strip()
                count = row.get('count') or row.get('counts') or 1

                if not phone or not name:
                    errors.append({'row': idx, 'reason': 'missing phone or name'})
                    continue



                # التحقق من صحة الرقم
                phone_valid = validate_phone(phone)
                if not phone_valid:
                    errors.append({'row': idx, 'reason': 'invalid phone'})
                    continue

                # توحيد الرقم قبل التخزين
                phone_normalized = normalize_phone(phone_valid)




                try:
                    count = int(count)
                except:
                    count = 1

                try:
                    number_obj, created_n = Number.objects.get_or_create(phone=phone_normalized)
                    if created_n:
                        created_numbers += 1

                    name_entry, created_e = NameEntry.objects.get_or_create(
                        number=number_obj, name=name,
                        defaults={'count': count, 'source': 'import'}
                    )
                    if created_e:
                        created_names += 1
                    else:
                        name_entry.count = name_entry.count + count
                        name_entry.save()
                        updated_names += 1

                except Exception as e:
                    errors.append({'row': idx, 'reason': str(e)})

        except Exception as e:
            job.status = 'failed'
            job.error_log = [{'error': str(e)}]
            job.error_count = len(job.error_log)
            job.finished_at = timezone.now()
            job.save()
            return Response({"error": f"فشل قراءة الملف: {str(e)}"}, status=status.HTTP_400_BAD_REQUEST)

        # finalize job
        job.status = 'done'
        job.finished_at = timezone.now()
        job.created_numbers = created_numbers
        job.created_names = created_names
        job.updated_names = updated_names
        job.error_count = len(errors)
        job.error_log = errors
        job.save()

        return Response({
            "job_id": job.id,
            "created_numbers": created_numbers,
            "created_names": created_names,
            "updated_names": updated_names,
            "errors": errors
        }, status=status.HTTP_200_OK)
