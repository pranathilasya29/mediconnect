from django import forms
from .models import Appointment
from users.models import CustomUser

class AppointmentForm(forms.ModelForm):
    doctor = forms.ModelChoiceField(queryset=CustomUser.objects.filter(is_doctor=True))

    class Meta:
        model = Appointment
        fields = ['doctor', 'date', 'time_slot']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time_slot': forms.TimeInput(attrs={'type': 'time'}),
        }
