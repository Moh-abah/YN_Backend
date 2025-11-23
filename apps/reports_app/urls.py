from django.urls import path
from .views import CreateReportView, ListReportsView

urlpatterns = [
    path('add/', CreateReportView.as_view(), name='report-add'),
    path('list/', ListReportsView.as_view(), name='report-list'),
]
