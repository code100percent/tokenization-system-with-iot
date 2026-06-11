from django.urls import path
from .views import TokenServiceInfoListCreateView

urlpatterns = [
    path('', TokenServiceInfoListCreateView.as_view(), name='ts_info'),
    # path('update/', TokenServiceInfoListCreateView.as_view(), name='create_info'),  # New endpoint for creating info
]