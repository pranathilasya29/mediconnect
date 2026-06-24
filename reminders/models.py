from django.db import models
from users.models import CustomUser

class Reminder(models.Model):
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    medicine_name = models.CharField(max_length=100)
    time = models.TimeField()
    repeat_daily = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.medicine_name} at {self.time}"
