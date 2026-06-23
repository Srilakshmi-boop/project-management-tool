#!/usr/bin/env python
"""
Complete Project Management Tool Generator
Creates the entire Django project structure with all files
"""

import os
from pathlib import Path

def create_file(path, content):
    """Create a file with content"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Created: {path}")

def create_project():
    """Generate complete project structure"""
    
    base_dir = Path("project_management_tool")
    base_dir.mkdir(exist_ok=True)
    os.chdir(base_dir)
    
    print("Creating Project Management Tool...\n")
    
    # Create directories
    directories = [
        "project_management",
        "accounts/migrations",
        "projects/migrations",
        "tasks/migrations",
        "templates/auth",
        "templates/projects",
        "templates/tasks",
        "static/css",
        "static/js",
        "media/avatars",
        "media/projects",
        "logs",
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    # Project management settings
    create_file("project_management/__init__.py", "")
    
    create_file("project_management/settings.py", """import os
from pathlib import Path
from decouple import config, Csv
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = config('SECRET_KEY', default='django-insecure-key')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())

INSTALLED_APPS = [
    'daphne',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'channels',
    'django_filters',
    'accounts.apps.AccountsConfig',
    'projects.apps.ProjectsConfig',
    'tasks.apps.TasksConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

ROOT_URLCONF = 'project_management.urls'
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.debug',
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
    ]},
}]

WSGI_APPLICATION = 'project_management.wsgi.application'
DATABASES = {'default': {'ENGINE': config('DB_ENGINE', default='django.db.backends.sqlite3'),
    'NAME': config('DB_NAME', default=BASE_DIR / 'db.sqlite3')}}

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': ('rest_framework.authentication.SessionAuthentication',),
    'DEFAULT_PERMISSION_CLASSES': ('rest_framework.permissions.IsAuthenticated',),
}

CORS_ALLOWED_ORIGINS = ['localhost', '127.0.0.1']
LOG_DIR = BASE_DIR / 'logs'
LOG_DIR.mkdir(exist_ok=True)
""")
    
    create_file("project_management/urls.py", """from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/projects/', include('projects.urls')),
    path('api/tasks/', include('tasks.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
""")
    
    create_file("project_management/asgi.py", """import os
from django.core.asgi import get_asgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project_management.settings')
application = get_asgi_application()
""")
    
    create_file("project_management/wsgi.py", """import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project_management.settings')
application = get_wsgi_application()
""")
    
    # Accounts app
    create_file("accounts/__init__.py", "")
    create_file("accounts/apps.py", """from django.apps import AppConfig
class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
""")
    
    create_file("accounts/models.py", """from django.db import models
from django.contrib.auth.models import User
import uuid

class UserProfile(models.Model):
    ROLE_CHOICES = [('admin', 'Admin'), ('manager', 'Manager'), ('user', 'User')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} Profile"
    
    class Meta:
        verbose_name_plural = "User Profiles"
""")
    
    create_file("accounts/forms.py", """from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ('avatar', 'bio', 'phone')
""")
    
    create_file("accounts/views.py", """from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, UserProfileForm
from .models import UserProfile

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            username = form.cleaned_data.get('username')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=raw_password)
            login(request, user)
            return redirect('project_list')
    else:
        form = SignUpForm()
    return render(request, 'auth/signup.html', {'form': form})

@login_required
def profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'auth/profile.html', {'form': form, 'profile': profile})
""")
    
    create_file("accounts/urls.py", """from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('profile/', views.profile, name='profile'),
]
""")
    
    create_file("accounts/admin.py", """from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'created_at']
    list_filter = ['role', 'created_at']
""")
    
    create_file("accounts/migrations/__init__.py", "")
    
    # Projects app
    create_file("projects/__init__.py", "")
    create_file("projects/apps.py", """from django.apps import AppConfig
class ProjectsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'projects'
""")
    
    create_file("projects/models.py", """from django.db import models
from django.contrib.auth.models import User
import uuid

class Project(models.Model):
    STATUS_CHOICES = [('active', 'Active'), ('archived', 'Archived'), ('completed', 'Completed')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='owned_projects')
    image = models.ImageField(upload_to='projects/', null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name

class ProjectMember(models.Model):
    ROLE_CHOICES = [('admin', 'Admin'), ('member', 'Member'), ('viewer', 'Viewer')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='project_memberships')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    joined_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('project', 'user')
    
    def __str__(self):
        return f"{self.user.username} - {self.project.name}"

class Board(models.Model):
    BOARD_TYPE_CHOICES = [('kanban', 'Kanban'), ('list', 'List')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='boards')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    board_type = models.CharField(max_length=20, choices=BOARD_TYPE_CHOICES, default='kanban')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.project.name} - {self.name}"

class Column(models.Model):
    COLUMN_TYPE_CHOICES = [('todo', 'To Do'), ('in_progress', 'In Progress'), ('done', 'Done')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='columns')
    name = models.CharField(max_length=255)
    column_type = models.CharField(max_length=20, choices=COLUMN_TYPE_CHOICES)
    position = models.PositiveIntegerField(default=0)
    color = models.CharField(max_length=7, default='#3498db')
    
    class Meta:
        ordering = ['position']
    
    def __str__(self):
        return f"{self.board.name} - {self.name}"
""")
    
    create_file("projects/forms.py", """from django import forms
from .models import Project, Board, Column

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'description', 'image', 'status']

class BoardForm(forms.ModelForm):
    class Meta:
        model = Board
        fields = ['name', 'description', 'board_type']

class ColumnForm(forms.ModelForm):
    class Meta:
        model = Column
        fields = ['name', 'column_type', 'color', 'position']
""")
    
    create_file("projects/views.py", """from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Project, ProjectMember, Board, Column
from .forms import ProjectForm, BoardForm, ColumnForm

@login_required
def project_list(request):
    projects = Project.objects.filter(Q(owner=request.user) | Q(members__user=request.user)).distinct()
    return render(request, 'projects/project_list.html', {'projects': projects})

@login_required
def project_detail(request, pk):
    project = get_object_or_404(Project, id=pk)
    return render(request, 'projects/project_detail.html', {'project': project})

@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            ProjectMember.objects.create(project=project, user=request.user, role='admin')
            return redirect('project_detail', pk=project.id)
    else:
        form = ProjectForm()
    return render(request, 'projects/project_form.html', {'form': form})

@login_required
def board_detail(request, project_id, board_id):
    project = get_object_or_404(Project, id=project_id)
    board = get_object_or_404(Board, id=board_id, project=project)
    return render(request, 'projects/board_detail.html', {'project': project, 'board': board})
""")
    
    create_file("projects/urls.py", """from django.urls import path
from . import views

urlpatterns = [
    path('', views.project_list, name='project_list'),
    path('<uuid:pk>/', views.project_detail, name='project_detail'),
    path('create/', views.project_create, name='project_create'),
]
""")
    
    create_file("projects/admin.py", """from django.contrib import admin
from .models import Project, ProjectMember, Board, Column

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'status', 'created_at']
    list_filter = ['status', 'created_at']

@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    list_display = ['user', 'project', 'role']

@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ['name', 'project', 'board_type']

@admin.register(Column)
class ColumnAdmin(admin.ModelAdmin):
    list_display = ['name', 'board', 'column_type', 'position']
""")
    
    create_file("projects/migrations/__init__.py", "")
    
    # Tasks app
    create_file("tasks/__init__.py", "")
    create_file("tasks/apps.py", """from django.apps import AppConfig
class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tasks'
""")
    
    create_file("tasks/models.py", """from django.db import models
from django.contrib.auth.models import User
from projects.models import Column
import uuid

class Task(models.Model):
    PRIORITY_CHOICES = [('low', 'Low'), ('medium', 'Medium'), ('high', 'High'), ('critical', 'Critical')]
    STATUS_CHOICES = [('todo', 'To Do'), ('in_progress', 'In Progress'), ('done', 'Done'), ('blocked', 'Blocked')]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    column = models.ForeignKey(Column, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')
    assigned_to = models.ManyToManyField(User, related_name='assigned_tasks', blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_tasks')
    due_date = models.DateTimeField(null=True, blank=True)
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['position', 'created_at']
    
    def __str__(self):
        return self.title

class Comment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']

class Notification(models.Model):
    TYPE_CHOICES = [('task_assigned', 'Task Assigned'), ('comment', 'Comment Added'), ('update', 'Task Updated')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
""")
    
    create_file("tasks/forms.py", """from django import forms
from .models import Task, Comment

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'status', 'due_date', 'assigned_to']

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
""")
    
    create_file("tasks/views.py", """from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task, Comment
from .forms import TaskForm, CommentForm

@login_required
def task_list(request):
    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    comments = task.comments.all()
    return render(request, 'tasks/task_detail.html', {'task': task, 'comments': comments})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def comment_create(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.task = task
            comment.author = request.user
            comment.save()
            return redirect('task_detail', task_id=task.id)
    else:
        form = CommentForm()
    return render(request, 'tasks/comment_form.html', {'form': form, 'task': task})
""")
    
    create_file("tasks/urls.py", """from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('<uuid:task_id>/', views.task_detail, name='task_detail'),
    path('create/', views.task_create, name='task_create'),
    path('<uuid:task_id>/comment/', views.comment_create, name='comment_create'),
]
""")
    
    create_file("tasks/admin.py", """from django.contrib import admin
from .models import Task, Comment, Notification

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'status', 'created_by']
    list_filter = ['status', 'priority']
    filter_horizontal = ['assigned_to']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'task', 'created_at']

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['notification_type', 'user', 'is_read']
""")
    
    create_file("tasks/migrations/__init__.py", "")
    
    # Templates
    create_file("templates/base.html", """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Project Management Tool{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    {% block extra_css %}{% endblock %}
</head>
<body class="dark-theme">
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark border-bottom border-secondary">
        <div class="container-fluid">
            <a class="navbar-brand" href="/"><i class="fas fa-tasks"></i> ProjectHub</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    {% if user.is_authenticated %}
                    <li class="nav-item"><a class="nav-link" href="{% url 'project_list' %}">Projects</a></li>
                    <li class="nav-item"><a class="nav-link" href="{% url 'task_list' %}">Tasks</a></li>
                    <li class="nav-item"><a class="nav-link" href="{% url 'profile' %}">Profile</a></li>
                    <li class="nav-item"><a class="nav-link" href="{% url 'logout' %}">Logout</a></li>
                    {% else %}
                    <li class="nav-item"><a class="nav-link" href="{% url 'login' %}">Login</a></li>
                    <li class="nav-item"><a class="nav-link" href="{% url 'signup' %}">Sign Up</a></li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>
    
    <div class="container-fluid mt-4">
        {% block content %}{% endblock %}
    </div>
    
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
""")
    
    create_file("templates/auth/login.html", """{% extends 'base.html' %}
{% block title %}Login{% endblock %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card bg-dark border-secondary">
            <div class="card-header"><h4 class="card-title mb-0">Login</h4></div>
            <div class="card-body">
                <form method="post">{% csrf_token %}
                    <div class="mb-3">
                        <label for="id_username" class="form-label">Username</label>
                        <input type="text" class="form-control" id="id_username" name="username" required>
                    </div>
                    <div class="mb-3">
                        <label for="id_password" class="form-label">Password</label>
                        <input type="password" class="form-control" id="id_password" name="password" required>
                    </div>
                    <button type="submit" class="btn btn-primary w-100">Login</button>
                </form>
                <p class="text-center mt-3">Don't have account? <a href="{% url 'signup' %}">Sign Up</a></p>
            </div>
        </div>
    </div>
</div>
{% endblock %}
""")
    
    create_file("templates/auth/signup.html", """{% extends 'base.html' %}
{% block title %}Sign Up{% endblock %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card bg-dark border-secondary">
            <div class="card-header"><h4 class="card-title mb-0">Sign Up</h4></div>
            <div class="card-body">
                <form method="post">{% csrf_token %}
                    {{ form.as_p }}
                    <button type="submit" class="btn btn-primary w-100">Sign Up</button>
                </form>
                <p class="text-center mt-3">Already have account? <a href="{% url 'login' %}">Login</a></p>
            </div>
        </div>
    </div>
</div>
{% endblock %}
""")
    
    create_file("templates/projects/project_list.html", """{% extends 'base.html' %}
{% block title %}Projects{% endblock %}
{% block content %}
<div class="row mb-4">
    <div class="col-md-12">
        <h2>My Projects</h2>
        <a href="{% url 'project_create' %}" class="btn btn-primary"><i class="fas fa-plus"></i> New Project</a>
    </div>
</div>
<div class="row">
    {% for project in projects %}
    <div class="col-md-4 mb-4">
        <div class="card bg-dark border-secondary h-100">
            <div class="card-body">
                <h5 class="card-title">{{ project.name }}</h5>
                <p class="card-text">{{ project.description|truncatewords:15 }}</p>
                <a href="{% url 'project_detail' project.id %}" class="btn btn-sm btn-primary">View</a>
            </div>
        </div>
    </div>
    {% empty %}
    <div class="col-md-12"><p class="text-muted">No projects. <a href="{% url 'project_create' %}">Create one</a></p></div>
    {% endfor %}
</div>
{% endblock %}
""")
    
    create_file("templates/projects/project_form.html", """{% extends 'base.html' %}
{% block title %}Create Project{% endblock %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card bg-dark border-secondary">
            <div class="card-header"><h4 class="card-title mb-0">Create Project</h4></div>
            <div class="card-body">
                <form method="post" enctype="multipart/form-data">{% csrf_token %}
                    {{ form.as_p }}
                    <button type="submit" class="btn btn-primary">Create</button>
                    <a href="{% url 'project_list' %}" class="btn btn-secondary">Cancel</a>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
""")
    
    create_file("templates/tasks/task_list.html", """{% extends 'base.html' %}
{% block title %}My Tasks{% endblock %}
{% block content %}
<div class="row mb-4">
    <div class="col-md-12">
        <h2>My Tasks</h2>
        <a href="{% url 'task_create' %}" class="btn btn-primary"><i class="fas fa-plus"></i> New Task</a>
    </div>
</div>
<div class="table-responsive">
    <table class="table table-dark table-striped">
        <thead>
            <tr>
                <th>Title</th>
                <th>Priority</th>
                <th>Status</th>
                <th>Due Date</th>
                <th>Action</th>
            </tr>
        </thead>
        <tbody>
            {% for task in tasks %}
            <tr>
                <td>{{ task.title }}</td>
                <td><span class="badge bg-warning">{{ task.priority }}</span></td>
                <td><span class="badge bg-info">{{ task.status }}</span></td>
                <td>{{ task.due_date|date:"M d, Y" }}</td>
                <td><a href="{% url 'task_detail' task.id %}" class="btn btn-sm btn-primary">View</a></td>
            </tr>
            {% empty %}
            <tr><td colspan="5" class="text-center text-muted">No tasks assigned</td></tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}
""")
    
    # Static files
    create_file("static/css/style.css", """:root {
    --primary: #6366f1;
    --secondary: #8b5cf6;
}

body.dark-theme {
    background-color: #111827;
    color: #f3f4f6;
}

.bg-dark {
    background-color: #1f2937 !important;
}

.card {
    background-color: #1f2937 !important;
    border-color: #374151 !important;
}

.table-dark {
    background-color: #1f2937 !important;
}

.table-dark tbody tr {
    border-color: #374151;
}

.btn-primary {
    background-color: var(--primary);
    border-color: var(--primary);
}

.btn-primary:hover {
    background-color: #4f46e5;
}

.navbar-dark {
    background-color: #1f2937 !important;
}

.border-secondary {
    border-color: #374151 !important;
}
""")
    
    create_file("static/js/main.js", "console.log('ProjectHub Loaded');")
    
    # Root files
    create_file("README.md", """# Project Management Tool

Complete Django-based project management application.

## Installation

1. Create virtual environment:
   python -m venv venv
   source venv/bin/activate

2. Install dependencies:
   pip install -r requirements.txt

3. Setup environment:
   cp .env.example .env

4. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

5. Create superuser:
   python manage.py createsuperuser

6. Run server:
   python manage.py runserver

Access at http://localhost:8000
Admin at http://localhost:8000/admin
""")
    
    print("✅ Project created successfully!")
    print(f"📁 Location: {os.getcwd()}")

if __name__ == '__main__':
    create_project()
""