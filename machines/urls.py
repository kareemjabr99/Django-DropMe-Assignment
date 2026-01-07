from django.urls import path
from .views import ActiveRVMListView

urlpatterns = [
    path('active/', ActiveRVMListView.as_view(), name='active-rvms'),
]
