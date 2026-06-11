from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from io import BytesIO
from django.core.files import File
import qrcode
from django.conf import settings
# Create your models here.

class Organisation(models.Model):
    org_name = models.CharField(max_length=100)
    admin = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):
        return self.org_name
    
class TokenService(models.Model):
    organisation = models.ForeignKey(Organisation, on_delete=models.CASCADE)
    service_name = models.CharField(max_length=100)
    num_tokens = models.PositiveIntegerField()
    end_time = models.DateTimeField()
    Active_status = models.BooleanField(default=True)
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True)
    form_link = models.URLField(blank=True, null=True)


    def save(self, *args, **kwargs):
        creating = self._state.adding  # check if new object
        super().save(*args, **kwargs)

        form_link = f"{settings.SITE_DOMAIN}/get_token/{self.id}/"
        self.form_link = form_link

        qr = qrcode.make(form_link)
        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        file_name = f"service-{self.id}-qr.png"
        self.qr_code.save(file_name, File(buffer), save=False)

        if creating:  # only update once after initial creation
            super().save(update_fields=['form_link', 'qr_code'])

class Token(models.Model):
    service = models.ForeignKey(TokenService, on_delete=models.CASCADE)
    token_number = models.PositiveIntegerField()
    person_name = models.CharField(max_length=100)
    person_number = models.CharField(max_length=15)
    issued_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"Token {self.token_number} for {self.service.service_name}"
