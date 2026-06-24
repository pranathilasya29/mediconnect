from django import forms
from .models import Reminder

class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ['medicine_name', 'time', 'repeat_daily']
        widgets = {
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }
