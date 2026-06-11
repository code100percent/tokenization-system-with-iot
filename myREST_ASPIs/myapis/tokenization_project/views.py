from rest_framework import generics
from .models import TokenServiceInfo
from .serializers import TokenServiceInfoSerializer


class TokenServiceInfoListCreateView(generics.ListCreateAPIView):
    queryset = TokenServiceInfo.objects.all()
    serializer_class = TokenServiceInfoSerializer