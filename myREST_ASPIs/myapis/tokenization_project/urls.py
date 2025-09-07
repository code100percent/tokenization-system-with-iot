from django.urls import path
from .views import TokenServiceInfoView

urlpatterns = [
    path('ts/', TokenServiceInfoView.as_view(), name='ts_info'),
]