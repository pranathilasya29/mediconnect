from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_meal_plan, name='create_meal_plan'),
    path('view/', views.view_meal_plans, name='view_meal_plans'),
]
