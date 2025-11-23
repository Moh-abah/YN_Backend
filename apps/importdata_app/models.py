from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

STATUS_CHOICES = (
    ('pending', 'Pending'),
    ('processing', 'Processing'),
    ('done', 'Done'),
    ('failed', 'Failed'),
)

class ImportJob(models.Model):
    uploaded_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    filename = models.CharField(max_length=255)
    original_filename = models.CharField(max_length=255, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    created_numbers = models.PositiveIntegerField(default=0)
    created_names = models.PositiveIntegerField(default=0)
    updated_names = models.PositiveIntegerField(default=0)
    error_count = models.PositiveIntegerField(default=0)
    error_log = models.JSONField(default=list, blank=True)  # requires Django 3.1+

    def __str__(self):
        return f"ImportJob #{self.id} - {self.filename} ({self.status})"
