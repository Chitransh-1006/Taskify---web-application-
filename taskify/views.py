from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from .models import Task
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from datetime import date
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Case, When, IntegerField

def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
        
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        
        if not username or not password:
            return render(request, "taskify/login.html", {
                "message": "Both fields are required",
                "hide_navbar": True
            })
            
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        return render(request, "taskify/login.html", {
            "message": "Invalid credentials",
            "hide_navbar": True
        })
    return render(request, "taskify/login.html", {"hide_navbar": True})

def logout_view(request):
    logout(request)
    return redirect('login_view')

def register(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_pass = request.POST.get('confirm_pass', '').strip()

        if not all([username, email, password, confirm_pass]):
            return render(request, "taskify/register.html", {
                "message": "All fields are required",
                "hide_navbar": True
            })

        if password != confirm_pass:
            return render(request, "taskify/register.html", {
                "message": "Passwords don't match",
                "hide_navbar": True
            })

        try:
            user = User.objects.create_user(username, email, password)
            login(request, user)
            return redirect('index')
        except IntegrityError:
            return render(request, "taskify/register.html", {
                "message": "Username exists",
                "hide_navbar": True
            })
    return render(request, "taskify/register.html", {"hide_navbar": True})

@login_required
def index(request):
    tasks = Task.objects.filter(user=request.user).annotate(
    priority_order=Case(
        When(priority='high', then=3),
        When(priority='medium', then=2),
        When(priority='low', then=1),
        output_field=IntegerField(),
        )
    ).order_by('-priority_order', 'due_date', 'time')
    paginator = Paginator(tasks,5)
    page_no = request.GET.get("page")
    tasks = paginator.get_page(page_no)
    return render(request, "taskify/index.html", {
        "tasks": tasks
    })

@login_required
def add_task(request):
    if request.method == "POST":
        try:
            Task.objects.create(
                user=request.user,
                title=request.POST.get('title'),
                description=request.POST.get('description'),
                priority=request.POST.get('priority', 'medium'),
                category=request.POST.get('category', 'personal'),
                due_date=request.POST.get('due_date')
            )
            messages.success(request, "Task added successfully!")
            return redirect('index')
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
    return render(request, "taskify/add_task.html")

@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == "POST":
        task.title = request.POST.get('title', task.title)
        task.description = request.POST.get('description', task.description)
        task.priority = request.POST.get('priority', task.priority)
        task.category = request.POST.get('category', task.category)
        task.due_date = request.POST.get('due_date', task.due_date)
        task.save()
        return redirect('index')
    return render(request, "taskify/edit_task.html", {"task": task,"priority_choices": Task.priority_choices,"category_choices": Task.category_choices})

@csrf_exempt
@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == "POST":
        task.delete()
        return redirect('index')
    return redirect('index')

@login_required
def toggle_complete(request, task_id):
    if request.method == "POST":
        task = get_object_or_404(Task, pk=task_id, user=request.user)
        task.completed = not task.completed
        task.save()
    return redirect('index')

@login_required
def dashboard(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, "taskify/dashboard.html", {
        "total_tasks": tasks.count(),
        "completed_tasks": tasks.filter(completed=True).count(),
        "pending_tasks": tasks.filter(completed=False).count(),
        "overdue": tasks.filter(due_date__lt=date.today(), completed=False).count(),
    })

@login_required
def completed_tasks(request):
    return render(request, "taskify/index.html", {
        "tasks": Task.objects.filter(user=request.user, completed=True)
    })

@login_required
def pending_tasks(request):
    return render(request, "taskify/index.html", {
        "tasks": Task.objects.filter(user=request.user, completed=False)
    })
