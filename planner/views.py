from django.shortcuts import render, redirect
from .models import Task, Subject, Goal
from .forms import TaskForm

def dashboard(request):
    tasks = Task.objects.all()
    completed = tasks.filter(is_completed=True).count()
    pending = tasks.filter(is_completed=False).count()

    context = {
        'tasks': tasks,
        'completed': completed,
        'pending': pending
    }
    return render(request, 'dashboard.html', context)


def create_task(request):
    form = TaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('dashboard')
    return render(request, 'create_task.html', {'form': form})


def subjects(request):
    subjects = Subject.objects.all()
    return render(request, 'subjects.html', {'subjects': subjects})


def goals(request):
    goals = Goal.objects.all()
    return render(request, 'goals.html', {'goals': goals})
