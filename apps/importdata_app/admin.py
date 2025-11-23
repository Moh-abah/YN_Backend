from django.contrib import admin
from .models import ImportJob

@admin.register(ImportJob)
class ImportJobAdmin(admin.ModelAdmin):
    list_display = ('id','original_filename','status','uploaded_by','created_at','started_at','finished_at',
                    'created_numbers','created_names','updated_names','error_count')
    readonly_fields = ('error_log',)
    search_fields = ('original_filename','uploaded_by__username')
    list_filter = ('status','created_at')
