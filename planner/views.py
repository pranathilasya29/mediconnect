from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import MealPlanForm
from .models import MealPlan

@login_required
def create_meal_plan(request):
    if request.method == 'POST':
        form = MealPlanForm(request.POST)
        if form.is_valid():
            plan = form.save(commit=False)
            plan.patient = request.user
            plan.save()
            return redirect('view_meal_plans')
    else:
        form = MealPlanForm()
    return render(request, 'planner/create_plan.html', {'form': form})

@login_required
def view_meal_plans(request):
    plans = MealPlan.objects.filter(patient=request.user).order_by('-created_at')
    return render(request, 'planner/view_plans.html', {'plans': plans})
