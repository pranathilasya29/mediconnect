from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PrescriptionForm
from .models import Prescription

@login_required
def upload_prescription(request):
    if request.method == 'POST':
        form = PrescriptionForm(request.POST, request.FILES)
        if form.is_valid():
            prescription = form.save(commit=False)
            prescription.patient = request.user
            prescription.save()
            return redirect('list_prescriptions')
    else:
        form = PrescriptionForm()
    return render(request, 'prescriptions/upload.html', {'form': form})

@login_required
def list_prescriptions(request):
    prescriptions = Prescription.objects.filter(patient=request.user).order_by('-uploaded_at')
    return render(request, 'prescriptions/list.html', {'prescriptions': prescriptions})
