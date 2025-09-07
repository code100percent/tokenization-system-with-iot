from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from io import BytesIO
from django.core.files import File
import qrcode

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
    status_info = models.CharField(max_length=50, default='Active')
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True)

    def get_absolute_url(self):
        return reverse("client_token_service_detail", args=[str(self.id)])

    def save(self, *args, **kwargs):

        super().save(*args, **kwargs)

        qr = qrcode.make(f"http://127.0.0.1:8000{self.get_absolute_url()}")

        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        file_name = f"service-{self.id}-qr.png"
        self.qr_code.save(file_name, File(buffer), save=False)

        super().save(update_fields=['qr_code'])


    def __str__(self):
        return self.service_name