from rest_framework import serializers
from .models import TokenService_info

class TokenServiceInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TokenService_info
        fields = ['form_link', 'next_token_number', 'max_tokens', 'next_turn_id', 'next_turn_name']