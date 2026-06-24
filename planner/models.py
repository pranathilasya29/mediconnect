from django.db import models
from users.models import CustomUser

class MealPlan(models.Model):
    patient = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    health_issue = models.CharField(max_length=100)
    breakfast = models.TextField()
    lunch = models.TextField()
    dinner = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.username} - {self.health_issue}"
