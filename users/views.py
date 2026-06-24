from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import CustomUserCreationForm, PatientProfileForm
from .models import PatientProfile, CustomUser

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        role = request.POST['role']
        user = authenticate(request, username=username, password=password)
        if user is not None and ((role == 'doctor' and user.is_doctor) or (role == 'patient' and user.is_patient)):
            login(request, user)
            return redirect('profile')
        else:
            return render(request, 'users/login.html', {'error': 'Invalid credentials or role mismatch'})
    return render(request, 'users/login.html')

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            role = form.cleaned_data['role']
            user.is_doctor = (role == 'doctor')
            user.is_patient = (role == 'patient')
            user.save()
            if user.is_patient:
                PatientProfile.objects.create(user=user)
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    profile = None
    if request.user.is_patient:
        profile = PatientProfile.objects.get(user=request.user)
    return render(request, 'users/profile.html', {'user': request.user, 'profile': profile})

def logout_view(request):
    logout(request)
    return redirect('login')
