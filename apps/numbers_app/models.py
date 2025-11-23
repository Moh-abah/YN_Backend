from django.db import models

class Number(models.Model):
    phone = models.CharField(max_length=20, unique=True , db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.phone


class NameEntry(models.Model):
    number = models.ForeignKey(Number, on_delete=models.CASCADE, related_name='names')

    name = models.CharField(max_length=255, db_index=True)
    count = models.PositiveIntegerField(default=1)
    source = models.CharField(max_length=50, default='user')  # user/system/import
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.number.phone}"
