from django.urls import path
from .views import SearchNumberView, AddNameToNumberView

urlpatterns = [
    path('search/', SearchNumberView.as_view(), name='search-number'),
    path('add-name/', AddNameToNumberView.as_view(), name='add-name'),
]
