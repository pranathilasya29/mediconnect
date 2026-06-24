from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_reminder, name='create_reminder'),
    path('timer/', views.reminder_timer, name='reminder_timer'),
]
