from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_prescription, name='upload_prescription'),
    path('list/', views.list_prescriptions, name='list_prescriptions'),
]
