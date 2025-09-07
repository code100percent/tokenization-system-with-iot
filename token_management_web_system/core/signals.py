from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import TokenService



# @receiver(post_save, sender=TokenService)
# def generate_qr_code(sender, instance, created, **kwargs):
#     if created:
        