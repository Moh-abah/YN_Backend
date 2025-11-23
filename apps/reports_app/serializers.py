from rest_framework import serializers
from .models import Report
from numbers_app.serializers import NumberSerializer

class ReportCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields = ['id', 'number', 'report_type', 'message']

class ReportSerializer(serializers.ModelSerializer):
    number = NumberSerializer()
    class Meta:
        model = Report
        fields = ['id', 'number', 'report_type', 'message', 'created_at', 'handled']
