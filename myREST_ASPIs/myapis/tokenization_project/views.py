from rest_framework import generics
from .models import TokenService_info
from .serializers import TokenServiceInfoSerializer

class TokenServiceInfoList(generics.ListCreateAPIView):
    queryset = TokenService_info.objects.all()
    serializer_class = TokenServiceInfoSerializer

class TokenServiceInfoDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = TokenService_info.objects.all()
    serializer_class = TokenServiceInfoSerializer

class TokenServiceInfoView(generics.RetrieveAPIView):
    queryset = TokenService_info.objects.all()
    serializer_class = TokenServiceInfoSerializer

    def get_object(self):
        return self.queryset.first()