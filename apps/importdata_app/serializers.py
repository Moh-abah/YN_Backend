from rest_framework import serializers
from .models import ImportJob

class ImportJobSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImportJob
        fields = '__all__'
        read_only_fields = ('status','created_at','started_at','finished_at',
                            'created_numbers','created_names','updated_names','error_count','error_log')
