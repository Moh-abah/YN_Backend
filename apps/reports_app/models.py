from django.db import models
from numbers_app.models import Number

REPORT_TYPES = (
    ('spam', 'Spam / مزعج'),
    ('fraud', 'Fraud / احتيال'),
    ('marketing', 'Marketing / تسويق'),
    ('other', 'Other'),
)

class Report(models.Model):
    number = models.ForeignKey(Number, on_delete=models.CASCADE, related_name='reports')
    report_type = models.CharField(max_length=30, choices=REPORT_TYPES)
    message = models.TextField(blank=True, null=True)
    reporter_ip = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)  # whether admin reviewed it
    handled_by = models.CharField(max_length=150, blank=True, null=True)

    def __str__(self):
        return f"{self.number.phone} - {self.report_type}"
