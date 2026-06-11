from rest_framework import serializers
from .models import TokenServiceInfo

class TokenServiceInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TokenServiceInfo
        fields = ['form_link', 'next_turn_token_number', 'max_tokens', 'next_turn_id', 'next_turn_name']