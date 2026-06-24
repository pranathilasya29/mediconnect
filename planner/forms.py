from django import forms
from .models import MealPlan

class MealPlanForm(forms.ModelForm):
    class Meta:
        model = MealPlan
        fields = ['health_issue', 'breakfast', 'lunch', 'dinner']
        widgets = {
            'health_issue': forms.TextInput(attrs={'placeholder': 'e.g. Diabetes, Hypertension'}),
            'breakfast': forms.Textarea(attrs={'rows': 2}),
            'lunch': forms.Textarea(attrs={'rows': 2}),
            'dinner': forms.Textarea(attrs={'rows': 2}),
        }
