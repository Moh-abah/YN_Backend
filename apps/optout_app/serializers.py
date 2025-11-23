from rest_framework import serializers
from .models import OptOutRequest

class OptOutRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = OptOutRequest
        fields = ['id', 'phone', 'reason', 'requester_email', 'status', 'admin_note', 'created_at']
        read_only_fields = ['status', 'admin_note', 'created_at']
