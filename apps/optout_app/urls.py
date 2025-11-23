from django.urls import path
from .views import CreateOptOutView, ListOptOutView

urlpatterns = [
    path('request/', CreateOptOutView.as_view(), name='optout-request'),
    path('list/', ListOptOutView.as_view(), name='optout-list'),
]
