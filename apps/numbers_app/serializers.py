from rest_framework import serializers
from .models import Number, NameEntry

class NameEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = NameEntry
        fields = ['id', 'name', 'count', 'source', 'created_at']

class NumberSerializer(serializers.ModelSerializer):

    names = serializers.SerializerMethodField()

    class Meta:
        model = Number
        fields = ['id', 'phone', 'created_at', 'names']

    def get_names(self, obj):
        filter_name = None
        request = self.context.get('request', None)
        if request:
            filter_name = request.query_params.get('name') or request.query_params.get('q')

        qs = obj.names.all()
        if filter_name:
           
            qs = qs.filter(name__icontains=filter_name)

        return NameEntrySerializer(qs, many=True).data
