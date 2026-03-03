from django.shortcuts import render
from .models import Todo

def task_list(request):
    tasks = Todo.objects.all()
    return render(request, 'index.html', {'tasks': tasks})
