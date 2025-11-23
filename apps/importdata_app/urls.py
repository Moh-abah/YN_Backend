from django.urls import path
from .views import CSVImportView

urlpatterns = [
    path('csv-upload/', CSVImportView.as_view(), name='csv-upload'),
]
