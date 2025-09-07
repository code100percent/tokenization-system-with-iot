from django.db import models

class TokenService_info(models.Model):
    form_link = models.URLField()
    next_token_number = models.IntegerField()
    max_tokens = models.IntegerField()
    next_turn_id = models.IntegerField()
    next_turn_name = models.CharField(max_length=255)

    def __str__(self):
        return f"TokenService_info {self.next_turn_name} (ID: {self.next_turn_id})"