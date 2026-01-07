from django.urls import path
from .views import DepositView, UserSummaryView

urlpatterns = [
    path('deposit/', DepositView.as_view(), name='deposit'),
    path('summary/', UserSummaryView.as_view(), name='summary'),
]
