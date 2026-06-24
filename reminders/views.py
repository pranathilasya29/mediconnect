from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ReminderForm
from .models import Reminder

@login_required
def create_reminder(request):
    if request.method == 'POST':
        form = ReminderForm(request.POST)
        if form.is_valid():
            reminder = form.save(commit=False)
            reminder.patient = request.user
            reminder.save()
            return redirect('reminder_timer')
    else:
        form = ReminderForm()
    return render(request, 'reminders/create_reminder.html', {'form': form})

@login_required
def reminder_timer(request):
    reminders = Reminder.objects.filter(patient=request.user)
    return render(request, 'reminders/timer.html', {'reminders': reminders})
