from django import forms
from .models import Prescription
from users.models import CustomUser

class PrescriptionForm(forms.ModelForm):
    doctor = forms.ModelChoiceField(queryset=CustomUser.objects.filter(is_doctor=True))

    class Meta:
        model = Prescription
        fields = ['doctor', 'file']
