from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, PatientProfile

class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = [('patient', 'Patient'), ('doctor', 'Doctor')]
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2', 'role']

class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = ['medical_history', 'certificates', 'prescriptions']
