from django.db import models

class TokenServiceInfo(models.Model):
    token_service_id = models.CharField(max_length=255, unique=True)
    token_service_name = models.CharField(max_length=255)
    form_link = models.URLField()
    max_tokens = models.IntegerField()
    next_turn_token_number = models.IntegerField()
    next_turn_id = models.IntegerField()
    next_turn_name = models.CharField(max_length=255)


    def __str__(self):
        return f"TokenService_info {self.next_turn_name} (ID: {self.next_turn_id})"