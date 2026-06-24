from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    is_doctor = models.BooleanField(default=False)
    is_patient = models.BooleanField(default=True)

class PatientProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    medical_history = models.TextField(blank=True)
    certificates = models.FileField(upload_to='certificates/', blank=True, null=True)
    prescriptions = models.FileField(upload_to='prescriptions/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"
