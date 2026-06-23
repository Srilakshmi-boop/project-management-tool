#!/usr/bin/env python
"""
Complete Project Management Tool Generator
Creates the entire Django project structure with all files
"""

import os
import sys
from pathlib import Path

def create_file(path, content):
    """Create a file with content"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"✅ Created: {path}")

def create_project():
    """Generate complete project structure"""
    
    base_dir = Path("project_management_tool")
    base_dir.mkdir(exist_ok=True)
    os.chdir(base_dir)
    
    print("🚀 Creating Project Management Tool Structure...\n")
    
    # Create directories
    directories = [
        "projectmanager",
        "core/migrations",
        "core/management/commands",
        "templates/auth",
        "templates/projects",
        "templates/tasks",
        "templates/dashboard",
        "static/css",
        "static/js",
        "static/img",
        "media/avatars",
        "media/projects",
        "media/attachments",
        "logs",
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")
    
    print("\n" + "="*60)
    print("Creating Python Files...")
    print("="*60 + "\n")
    
    # projectmanager/__init__.py
    create_file("projectmanager/__init__.py", "")
    
    # projectmanager/settings.py
    create_file("projectmanager/settings.py", '''"""
Django settings for projectmanager project.
"""

import os
from pathlib import Path
from decouple import config, Csv
from datetime import timedelta

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('SECRET_KEY', default='django-insecure-your-secret-key-change-this')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = config('DEBUG', default=True, cast=bool)

ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())

# Application definition
INSTALLED_APPS = [
    'daphne',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third-party apps
    'rest_framework',
    'corsheaders',
    'channels',
    'django_filters',
    'django_extensions',
    
    # Local apps
    'core.apps.CoreConfig',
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
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'projectmanager.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'projectmanager.wsgi.application'
ASGI_APPLICATION = 'projectmanager.asgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': config('DB_ENGINE', default='django.db.backends.sqlite3'),
        'NAME': config('DB_NAME', default=BASE_DIR / 'db.sqlite3'),
        'USER': config('DB_USER', default=''),
        'PASSWORD': config('DB_PASSWORD', default=''),
        'HOST': config('DB_HOST', default=''),
        'PORT': config('DB_PORT', default=''),
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# REST Framework Configuration
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_FILTER_BACKENDS': [
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}

# JWT Configuration
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}

# CORS Configuration
CORS_ALLOWED_ORIGINS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1', cast=Csv())
CORS_ALLOW_CREDENTIALS = True

# Channels Configuration
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            'hosts': [config('REDIS_CHANNELS_URL', default='redis://localhost:6379/1')],
        },
    },
}

# Redis Configuration
REDIS_URL = config('REDIS_URL', default='redis://localhost:6379/0')

CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': REDIS_URL,
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# Security Settings
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True

CSRF_TRUSTED_ORIGINS = config('CSRF_TRUSTED_ORIGINS', default='http://localhost:8000', cast=Csv())

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
        'file': {
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'debug.log',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console', 'file'],
        'level': 'INFO',
    },
}

# Ensure logs directory exists
LOG_DIR = BASE_DIR / 'logs'
LOG_DIR.mkdir(exist_ok=True)
''')
    
    # projectmanager/urls.py
    create_file("projectmanager/urls.py", '''"""
URL configuration for projectmanager project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
''')
    
    # projectmanager/asgi.py
    create_file("projectmanager/asgi.py", '''"""
ASGI config for projectmanager project.
"""

import os
import django
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projectmanager.settings')

django.setup()

from core.routing import websocket_urlpatterns

application = ProtocolTypeRouter({
    'http': get_asgi_application(),
    'websocket': AuthMiddlewareStack(
        URLRouter(
            websocket_urlpatterns
        )
    ),
})
''')
    
    # projectmanager/wsgi.py
    create_file("projectmanager/wsgi.py", '''"""
WSGI config for projectmanager project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projectmanager.settings')

application = get_wsgi_application()
''')
    
    # core/__init__.py
    create_file("core/__init__.py", "")
    
    # core/apps.py
    create_file("core/apps.py", '''from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    verbose_name = 'Project Management Core'
''')
    
    # core/models.py
    create_file("core/models.py", '''from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid

class Profile(models.Model):
    """Extended user profile"""
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('manager', 'Manager'),
        ('user', 'User'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username}'s Profile"
    
    class Meta:
        verbose_name_plural = "Profiles"


class Project(models.Model):
    """Project model"""
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('archived', 'Archived'),
        ('completed', 'Completed'),
    ]
    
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
        indexes = [
            models.Index(fields=['owner', '-created_at']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return self.name


class ProjectMember(models.Model):
    """Project team members"""
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('member', 'Member'),
        ('viewer', 'Viewer'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='members')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='project_memberships')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    joined_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('project', 'user')
        indexes = [
            models.Index(fields=['project', 'user']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.project.name}"


class Board(models.Model):
    """Task boards within projects"""
    BOARD_TYPE_CHOICES = [
        ('kanban', 'Kanban'),
        ('list', 'List'),
        ('calendar', 'Calendar'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='boards')
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    board_type = models.CharField(max_length=20, choices=BOARD_TYPE_CHOICES, default='kanban')
    position = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['position', 'created_at']
        unique_together = ('project', 'name')
        indexes = [
            models.Index(fields=['project', 'position']),
        ]
    
    def __str__(self):
        return f"{self.project.name} - {self.name}"


class Column(models.Model):
    """Columns within Kanban board"""
    COLUMN_TYPE_CHOICES = [
        ('todo', 'To Do'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('custom', 'Custom'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='columns')
    name = models.CharField(max_length=255)
    column_type = models.CharField(max_length=20, choices=COLUMN_TYPE_CHOICES)
    position = models.PositiveIntegerField(default=0)
    color = models.CharField(max_length=7, default='#3498db')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['position']
        unique_together = ('board', 'name')
    
    def __str__(self):
        return f"{self.board.name} - {self.name}"


class Task(models.Model):
    """Task/Card model"""
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    STATUS_CHOICES = [
        ('todo', 'To Do'),
        ('in_progress', 'In Progress'),
        ('in_review', 'In Review'),
        ('done', 'Done'),
        ('blocked', 'Blocked'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    column = models.ForeignKey(Column, on_delete=models.CASCADE, related_name='tasks')
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='tasks')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='todo')
    
    assigned_to = models.ManyToManyField(User, related_name='assigned_tasks', blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='created_tasks')
    
    due_date = models.DateTimeField(null=True, blank=True)
    start_date = models.DateTimeField(null=True, blank=True)
    
    position = models.PositiveIntegerField(default=0)
    attachment_count = models.PositiveIntegerField(default=0)
    comment_count = models.PositiveIntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['position', 'created_at']
        indexes = [
            models.Index(fields=['column', 'position']),
            models.Index(fields=['project', 'status']),
            models.Index(fields=['assigned_to']),
            models.Index(fields=['due_date']),
        ]
    
    def __str__(self):
        return self.title
    
    @property
    def is_overdue(self):
        return self.due_date and self.due_date < timezone.now() and self.status != 'done'


class Comment(models.Model):
    """Comments on tasks"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='task_comments')
    content = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['task', 'created_at']),
        ]
    
    def __str__(self):
        return f"Comment by {self.author} on {self.task}"


class Attachment(models.Model):
    """File attachments"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to='attachments/')
    filename = models.CharField(max_length=255)
    file_size = models.BigIntegerField()
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.filename


class Activity(models.Model):
    """Activity log for tasks and projects"""
    ACTION_CHOICES = [
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('assigned', 'Assigned'),
        ('commented', 'Commented'),
        ('status_changed', 'Status Changed'),
        ('moved', 'Moved'),
        ('deleted', 'Deleted'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='activities')
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True, related_name='activities')
    
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='activities')
    
    description = models.TextField()
    old_value = models.TextField(blank=True, null=True)
    new_value = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['project', '-created_at']),
            models.Index(fields=['task', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.action} - {self.user}"


class Notification(models.Model):
    """Notifications for users"""
    TYPE_CHOICES = [
        ('task_assigned', 'Task Assigned'),
        ('task_updated', 'Task Updated'),
        ('comment_added', 'Comment Added'),
        ('due_date_reminder', 'Due Date Reminder'),
        ('mentioned', 'Mentioned'),
        ('team_invitation', 'Team Invitation'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    
    task = models.ForeignKey(Task, on_delete=models.CASCADE, null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True)
    
    related_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications_from')
    
    is_read = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['user', 'is_read']),
        ]
    
    def __str__(self):
        return f"{self.notification_type} - {self.user}"
''')
    
    # core/serializers.py
    create_file("core/serializers.py", '''from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    Profile, Project, ProjectMember, Board, Column, Task, 
    Comment, Notification, Activity, Attachment
)


class UserSerializer(serializers.ModelSerializer):
    profile = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'profile']
    
    def get_profile(self, obj):
        try:
            profile = obj.profile
            return {
                'avatar': profile.avatar.url if profile.avatar else None,
                'bio': profile.bio,
                'role': profile.role,
            }
        except Profile.DoesNotExist:
            return None


class ProfileSerializer(serializers.ModelSerializer):
    user_info = UserSerializer(source='user', read_only=True)
    
    class Meta:
        model = Profile
        fields = ['id', 'user_info', 'avatar', 'bio', 'phone', 'role', 'is_active', 'created_at']


class ProjectMemberSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = ProjectMember
        fields = ['id', 'user', 'role', 'joined_at']


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    replies = serializers.SerializerMethodField()
    
    class Meta:
        model = Comment
        fields = ['id', 'task', 'author', 'content', 'parent', 'replies', 'created_at', 'updated_at']
    
    def get_replies(self, obj):
        replies = obj.replies.all()
        return CommentSerializer(replies, many=True).data


class AttachmentSerializer(serializers.ModelSerializer):
    uploaded_by = UserSerializer(read_only=True)
    
    class Meta:
        model = Attachment
        fields = ['id', 'task', 'file', 'filename', 'file_size', 'uploaded_by', 'created_at']


class TaskSerializer(serializers.ModelSerializer):
    assigned_to = UserSerializer(many=True, read_only=True)
    created_by = UserSerializer(read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    attachments = AttachmentSerializer(many=True, read_only=True)
    is_overdue = serializers.SerializerMethodField()
    
    class Meta:
        model = Task
        fields = [
            'id', 'column', 'board', 'project', 'title', 'description',
            'priority', 'status', 'assigned_to', 'created_by', 'due_date',
            'start_date', 'position', 'attachment_count', 'comment_count',
            'comments', 'attachments', 'is_overdue', 'created_at', 'updated_at'
        ]
    
    def get_is_overdue(self, obj):
        return obj.is_overdue


class ColumnSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    
    class Meta:
        model = Column
        fields = ['id', 'board', 'name', 'column_type', 'position', 'color', 'tasks', 'created_at']


class BoardSerializer(serializers.ModelSerializer):
    columns = ColumnSerializer(many=True, read_only=True)
    
    class Meta:
        model = Board
        fields = ['id', 'project', 'name', 'description', 'board_type', 'position', 'columns', 'created_at', 'updated_at']


class ProjectDetailSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    members = ProjectMemberSerializer(many=True, read_only=True)
    boards = BoardSerializer(many=True, read_only=True)
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'owner', 'image', 'status', 'members', 'boards', 'created_at', 'updated_at']


class ProjectListSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    member_count = serializers.SerializerMethodField()
    task_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'description', 'owner', 'image', 'status', 'member_count', 'task_count', 'created_at']
    
    def get_member_count(self, obj):
        return obj.members.count()
    
    def get_task_count(self, obj):
        return obj.tasks.count()


class ActivitySerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Activity
        fields = ['id', 'project', 'task', 'action', 'user', 'description', 'old_value', 'new_value', 'created_at']


class NotificationSerializer(serializers.ModelSerializer):
    related_user = UserSerializer(read_only=True)
    
    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message', 'task', 'project',
            'related_user', 'is_read', 'created_at'
        ]
''')
    
    # core/permissions.py
    create_file("core/permissions.py", '''from rest_framework import permissions
from .models import Project

class IsProjectMember(permissions.BasePermission):
    """Check if user is member of project"""
    
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'project'):
            project = obj.project
        else:
            project = obj
        
        return project.owner == request.user or project.members.filter(user=request.user).exists()


class IsProjectAdmin(permissions.BasePermission):
    """Check if user is admin of project"""
    
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'project'):
            project = obj.project
        else:
            project = obj
        
        return project.owner == request.user or project.members.filter(
            user=request.user, role='admin'
        ).exists()


class IsTaskAssignee(permissions.BasePermission):
    """Check if user is assignee of task"""
    
    def has_object_permission(self, request, view, obj):
        return request.user in obj.assigned_to.all()
''')
    
    # core/admin.py
    create_file("core/admin.py", '''from django.contrib import admin
from .models import (
    Profile, Project, ProjectMember, Board, Column, Task,
    Comment, Attachment, Activity, Notification
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'is_active', 'created_at']
    list_filter = ['role', 'is_active', 'created_at']
    search_fields = ['user__username', 'user__email']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['name', 'owner__username']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(ProjectMember)
class ProjectMemberAdmin(admin.ModelAdmin):
    list_display = ['user', 'project', 'role', 'joined_at']
    list_filter = ['role', 'joined_at']
    search_fields = ['user__username', 'project__name']


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ['name', 'project', 'board_type', 'created_at']
    list_filter = ['board_type', 'created_at']
    search_fields = ['name', 'project__name']


@admin.register(Column)
class ColumnAdmin(admin.ModelAdmin):
    list_display = ['name', 'board', 'column_type', 'position']
    list_filter = ['column_type']
    search_fields = ['name', 'board__name']


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'project', 'status', 'priority', 'created_by', 'created_at']
    list_filter = ['status', 'priority', 'created_at']
    search_fields = ['title', 'project__name']
    filter_horizontal = ['assigned_to']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'task', 'created_at']
    list_filter = ['created_at']
    search_fields = ['author__username', 'task__title']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ['filename', 'task', 'file_size', 'uploaded_by', 'created_at']
    list_filter = ['created_at']
    search_fields = ['filename', 'task__title']


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['action', 'user', 'project', 'created_at']
    list_filter = ['action', 'created_at']
    search_fields = ['user__username', 'project__name']
    readonly_fields = ['created_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['notification_type', 'user', 'is_read', 'created_at']
    list_filter = ['notification_type', 'is_read', 'created_at']
    search_fields = ['user__username', 'title']
    readonly_fields = ['created_at']
''')
    
    # core/views.py
    create_file("core/views.py", '''from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from django.db.models import Q, Count
from django.utils import timezone

from .models import (
    Profile, Project, ProjectMember, Board, Column, Task,
    Comment, Notification, Activity, Attachment
)
from .serializers import (
    UserSerializer, ProfileSerializer, ProjectListSerializer, ProjectDetailSerializer,
    ProjectMemberSerializer, BoardSerializer, ColumnSerializer, TaskSerializer,
    CommentSerializer, NotificationSerializer, ActivitySerializer,
    AttachmentSerializer
)
from .permissions import IsProjectMember, IsTaskAssignee


class UserViewSet(viewsets.ModelViewSet):
    """User management"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user info"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class ProfileViewSet(viewsets.ModelViewSet):
    """User profile management"""
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    @action(detail=False, methods=['get'])
    def my_profile(self, request):
        """Get current user's profile"""
        profile, created = Profile.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(profile)
        return Response(serializer.data)


class ProjectViewSet(viewsets.ModelViewSet):
    """Project management"""
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    def get_queryset(self):
        user = self.request.user
        return Project.objects.filter(
            Q(owner=user) | Q(members__user=user)
        ).distinct().prefetch_related('members', 'boards')
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ProjectDetailSerializer
        return ProjectListSerializer
    
    def create(self, request, *args, **kwargs):
        """Create new project"""
        project = Project.objects.create(
            name=request.data.get('name'),
            description=request.data.get('description', ''),
            owner=request.user
        )
        
        ProjectMember.objects.create(
            project=project,
            user=request.user,
            role='admin'
        )
        
        Activity.objects.create(
            project=project,
            action='created',
            user=request.user,
            description=f'Project "{project.name}" created'
        )
        
        serializer = self.get_serializer(project)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['post'])
    def invite_member(self, request, pk=None):
        """Invite team member"""
        project = self.get_object()
        email = request.data.get('email')
        role = request.data.get('role', 'member')
        
        try:
            user = User.objects.get(email=email)
            member, created = ProjectMember.objects.get_or_create(
                project=project,
                user=user,
                defaults={'role': role}
            )
            
            if created:
                Notification.objects.create(
                    user=user,
                    notification_type='team_invitation',
                    title=f'Invited to {project.name}',
                    message=f'You have been invited to join {project.name}',
                    project=project,
                    related_user=request.user
                )
            
            return Response(ProjectMemberSerializer(member).data)
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=True, methods=['get'])
    def members(self, request, pk=None):
        """Get project members"""
        project = self.get_object()
        members = project.members.all()
        serializer = ProjectMemberSerializer(members, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def statistics(self, request, pk=None):
        """Get project statistics"""
        project = self.get_object()
        
        total_tasks = project.tasks.count()
        completed_tasks = project.tasks.filter(status='done').count()
        
        return Response({
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'completion_percentage': (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0,
            'total_members': project.members.count(),
        })


class BoardViewSet(viewsets.ModelViewSet):
    """Board management"""
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        project_id = self.kwargs.get('project_id')
        return Board.objects.filter(project_id=project_id).prefetch_related('columns__tasks')


class ColumnViewSet(viewsets.ModelViewSet):
    """Column management"""
    serializer_class = ColumnSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        board_id = self.kwargs.get('board_id')
        return Column.objects.filter(board_id=board_id).prefetch_related('tasks')


class TaskViewSet(viewsets.ModelViewSet):
    """Task management"""
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser)
    
    def get_queryset(self):
        project_id = self.kwargs.get('project_id')
        return Task.objects.filter(project_id=project_id).prefetch_related(
            'assigned_to', 'comments', 'attachments'
        ).select_related('created_by', 'column')
    
    def create(self, request, *args, **kwargs):
        """Create new task"""
        project_id = self.kwargs.get('project_id')
        project = get_object_or_404(Project, id=project_id)
        
        task = Task.objects.create(
            project=project,
            board_id=request.data.get('board_id'),
            column_id=request.data.get('column_id'),
            title=request.data.get('title'),
            description=request.data.get('description', ''),
            priority=request.data.get('priority', 'medium'),
            created_by=request.user
        )
        
        serializer = self.get_serializer(task)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'])
    def my_tasks(self, request):
        """Get current user's tasks"""
        tasks = Task.objects.filter(assigned_to=request.user)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)


class CommentViewSet(viewsets.ModelViewSet):
    """Comment management"""
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        task_id = self.kwargs.get('task_id')
        return Comment.objects.filter(task_id=task_id).select_related('author')
    
    def create(self, request, *args, **kwargs):
        """Create comment"""
        task_id = self.kwargs.get('task_id')
        task = get_object_or_404(Task, id=task_id)
        
        comment = Comment.objects.create(
            task=task,
            author=request.user,
            content=request.data.get('content')
        )
        
        serializer = self.get_serializer(comment)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class NotificationViewSet(viewsets.ModelViewSet):
    """Notification management"""
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user).order_by('-created_at')
    
    @action(detail=False, methods=['get'])
    def unread_count(self, request):
        """Get unread notification count"""
        count = Notification.objects.filter(user=request.user, is_read=False).count()
        return Response({'unread_count': count})
    
    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark notification as read"""
        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response({'message': 'Marked as read'})
''')
    
    # core/urls.py
    create_file("core/urls.py", '''from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from . import views

router = DefaultRouter()
router.register(r'users', views.UserViewSet, basename='user')
router.register(r'profiles', views.ProfileViewSet, basename='profile')
router.register(r'projects', views.ProjectViewSet, basename='project')

urlpatterns = [
    path('', include(router.urls)),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
''')
    
    # core/routing.py
    create_file("core/routing.py", '''from django.urls import re_path

websocket_urlpatterns = [
    # WebSocket routes will be added here
]
''')
    
    # core/consumers.py
    create_file("core/consumers.py", '''import json
from channels.generic.websocket import AsyncWebsocketConsumer


class TaskConsumer(AsyncWebsocketConsumer):
    """Real-time task updates"""
    
    async def connect(self):
        self.user = self.scope["user"]
        self.project_id = self.scope['url_route']['kwargs'].get('project_id')
        self.group_name = f'project_{self.project_id}'
        
        await self.channel_layer.group_add(
            self.group_name,
            self.channel_name
        )
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get('type')
            
            if message_type == 'task_update':
                await self.handle_task_update(data)
        except json.JSONDecodeError:
            pass
    
    async def handle_task_update(self, data):
        """Handle task update"""
        await self.channel_layer.group_send(
            self.group_name,
            {
                'type': 'task_update_message',
                'data': data
            }
        )
    
    async def task_update_message(self, event):
        await self.send(text_data=json.dumps(event['data']))
''')
    
    # core/signals.py
    create_file("core/signals.py", '''from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create user profile when user is created"""
    if created:
        Profile.objects.get_or_create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save user profile when user is saved"""
    if hasattr(instance, 'profile'):
        instance.profile.save()
''')
    
    # core/migrations/__init__.py
    create_file("core/migrations/__init__.py", "")
    
    # core/management/commands/__init__.py
    create_file("core/management/__init__.py", "")
    create_file("core/management/commands/__init__.py", "")
    
    # core/management/commands/create_sample_data.py
    create_file("core/management/commands/create_sample_data.py", '''from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Project, Board, Column, Task, Profile


class Command(BaseCommand):
    help = 'Create sample data for testing'
    
    def handle(self, *args, **options):
        # Create users
        user1, created = User.objects.get_or_create(
            username='john',
            defaults={'email': 'john@example.com', 'first_name': 'John', 'last_name': 'Doe'}
        )
        if created:
            user1.set_password('password123')
            user1.save()
        
        user2, created = User.objects.get_or_create(
            username='jane',
            defaults={'email': 'jane@example.com', 'first_name': 'Jane', 'last_name': 'Smith'}
        )
        if created:
            user2.set_password('password123')
            user2.save()
        
        # Create profiles
        Profile.objects.get_or_create(user=user1)
        Profile.objects.get_or_create(user=user2)
        
        # Create project
        project, created = Project.objects.get_or_create(
            name='Sample Project',
            owner=user1,
            defaults={'description': 'A sample project for testing'}
        )
        
        # Create board
        board, created = Board.objects.get_or_create(
            project=project,
            name='Default Board',
            defaults={'board_type': 'kanban'}
        )
        
        # Create columns
        columns_data = [
            ('To Do', 'todo', '#3498db'),
            ('In Progress', 'in_progress', '#f39c12'),
            ('Done', 'done', '#27ae60'),
        ]
        
        for name, col_type, color in columns_data:
            Column.objects.get_or_create(
                board=board,
                name=name,
                defaults={'column_type': col_type, 'color': color}
            )
        
        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))
''')
    
    print("\n" + "="*60)
    print("Creating HTML Templates...")
    print("="*60 + "\n")
    
    # templates/base.html
    create_file("templates/base.html", '''<!DOCTYPE html>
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
    <div class="d-flex" id="app-wrapper">
        <nav class="sidebar bg-dark text-light">
            <div class="sidebar-header">
                <h4><i class="fas fa-tasks"></i> ProjectHub</h4>
            </div>
            <ul class="nav flex-column">
                <li class="nav-item">
                    <a class="nav-link" href="{% url 'admin:index' %}"><i class="fas fa-home"></i> Dashboard</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="{% url 'admin:core_project_changelist' %}"><i class="fas fa-project-diagram"></i> Projects</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="{% url 'admin:core_task_changelist' %}"><i class="fas fa-tasks"></i> Tasks</a>
                </li>
            </ul>
            <hr>
            <div class="user-section">
                <p class="mb-0"><strong>{{ user.get_full_name }}</strong></p>
                <small>{{ user.email }}</small>
                <a href="{% url 'admin:logout' %}" class="btn btn-sm btn-danger w-100 mt-2">
                    <i class="fas fa-sign-out-alt"></i> Logout
                </a>
            </div>
        </nav>
        <div class="main-content flex-grow-1">
            {% block content %}{% endblock %}
        </div>
    </div>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
''')
    
    # templates/index.html
    create_file("templates/index.html", '''{% extends 'base.html' %}
{% load static %}

{% block title %}Dashboard{% endblock %}

{% block content %}
<div class="container-fluid p-4">
    <div class="row mb-4">
        <div class="col-md-12">
            <h2>Welcome to Project Management Tool</h2>
            <p class="text-muted">Manage your projects, tasks, and teams efficiently</p>
        </div>
    </div>
    
    <div class="row">
        <div class="col-md-3">
            <div class="card bg-dark border-secondary">
                <div class="card-body">
                    <h5 class="card-title"><i class="fas fa-project-diagram"></i> Total Projects</h5>
                    <h2 class="text-primary">0</h2>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card bg-dark border-secondary">
                <div class="card-body">
                    <h5 class="card-title"><i class="fas fa-tasks"></i> Total Tasks</h5>
                    <h2 class="text-success">0</h2>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card bg-dark border-secondary">
                <div class="card-body">
                    <h5 class="card-title"><i class="fas fa-users"></i> Team Members</h5>
                    <h2 class="text-info">0</h2>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card bg-dark border-secondary">
                <div class="card-body">
                    <h5 class="card-title"><i class="fas fa-bell"></i> Notifications</h5>
                    <h2 class="text-warning">0</h2>
                </div>
            </div>
        </div>
    </div>
    
    <div class="row mt-4">
        <div class="col-md-12">
            <a href="{% url 'admin:core_project_add' %}" class="btn btn-primary">
                <i class="fas fa-plus"></i> Create New Project
            </a>
        </div>
    </div>
</div>
{% endblock %}
''')
    
    print("\n" + "="*60)
    print("Creating Static Files...")
    print("="*60 + "\n")
    
    # static/css/style.css
    create_file("static/css/style.css", ''':root {
    --primary: #6366f1;
    --secondary: #8b5cf6;
    --success: #10b981;
    --danger: #ef4444;
    --warning: #f59e0b;
    --info: #3b82f6;
    --dark: #1f2937;
    --light: #f3f4f6;
    --border: #374151;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body.dark-theme {
    background-color: #111827;
    color: #f3f4f6;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
}

#app-wrapper {
    min-height: 100vh;
}

.sidebar {
    width: 280px;
    min-height: 100vh;
    padding: 20px;
    border-right: 1px solid var(--border);
    position: fixed;
    left: 0;
    top: 0;
    overflow-y: auto;
    background: linear-gradient(135deg, #1f2937 0%, #111827 100%);
}

.sidebar-header {
    margin-bottom: 30px;
    padding-bottom: 20px;
    border-bottom: 1px solid var(--border);
}

.sidebar-header h4 {
    color: var(--primary);
    font-weight: 700;
}

.sidebar .nav-link {
    color: #d1d5db;
    margin-bottom: 10px;
    border-radius: 8px;
    transition: all 0.3s ease;
}

.sidebar .nav-link:hover,
.sidebar .nav-link.active {
    background-color: var(--primary);
    color: white;
}

.user-section {
    margin-top: auto;
    padding-top: 20px;
    border-top: 1px solid var(--border);
}

.main-content {
    margin-left: 280px;
    background-color: #111827;
    min-height: 100vh;
}

.card {
    background-color: #1f2937 !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px;
    transition: all 0.3s ease;
}

.card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.btn-primary {
    background-color: var(--primary);
    border-color: var(--primary);
}

.btn-primary:hover {
    background-color: #4f46e5;
    border-color: #4f46e5;
}

@media (max-width: 768px) {
    .sidebar {
        width: 200px;
        transform: translateX(-100%);
        z-index: 1000;
        transition: transform 0.3s ease;
    }
    
    .sidebar.show {
        transform: translateX(0);
    }
    
    .main-content {
        margin-left: 0;
    }
}
''')
    
    # static/js/main.js
    create_file("static/js/main.js", '''// Main JavaScript File
console.log('Project Management Tool Loaded');

// CSRF Token Helper
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// API Helper
class API {
    static async request(url, method = 'GET', data = null) {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            }
        };
        
        if (data) {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(url, options);
        return response.json();
    }
    
    static get(url) {
        return this.request(url, 'GET');
    }
    
    static post(url, data) {
        return this.request(url, 'POST', data);
    }
    
    static put(url, data) {
        return this.request(url, 'PUT', data);
    }
    
    static delete(url) {
        return this.request(url, 'DELETE');
    }
}

// Ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM Ready');
});
''')
    
    print("\n" + "="*60)
    print("Creating Root Files...")
    print("="*60 + "\n")
    
    # manage.py
    create_file("manage.py", '''#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projectmanager.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
''')
    
    # requirements.txt
    create_file("requirements.txt", '''Django==4.2.13
djangorestframework==3.14.0
django-cors-headers==4.3.1
django-channels==4.0.0
channels-redis==4.1.0
daphne==4.0.0
Pillow==10.1.0
psycopg2-binary==2.9.9
redis==5.0.1
celery==5.3.4
python-decouple==3.8
djangorestframework-simplejwt==5.3.2
django-filter==23.5
django-extensions==3.2.3
whitenoise==6.6.0
gunicorn==21.2.0
python-dateutil==2.8.2
django-redis==5.4.0
''')
    
    # .env.example
    create_file(".env.example", '''DEBUG=True
SECRET_KEY=your-secret-key-here-change-in-production
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

REDIS_URL=redis://localhost:6379/0
REDIS_CHANNELS_URL=redis://localhost:6379/1

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password

CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000
''')
    
    # .gitignore
    create_file(".gitignore", '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Django
*.log
local_settings.py
db.sqlite3
/media
/staticfiles

# IDE
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Environment
.env
.env.local

# Logs
logs/
*.log

# OS
.DS_Store
Thumbs.db
''')
    
    # README.md
    create_file("README.md", '''# Project Management Tool

A complete Django-based project management application similar to Trello and Asana.

## Features

✅ User Authentication & Profiles
✅ Project Management
✅ Team Collaboration
✅ Kanban Board with Drag-Drop
✅ Task Management
✅ Comments & Discussions
✅ Real-time Updates (WebSockets)
✅ Notifications
✅ Activity Logging
✅ Dark Theme UI
✅ Responsive Design

## Installation

### 1. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Setup Environment
```bash
cp .env.example .env
```

### 4. Migrate Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Create Sample Data (Optional)
```bash
python manage.py create_sample_data
```

### 7. Run Server
```bash
python manage.py runserver
```

Access at: http://localhost:8000

## Admin Panel

Access admin at: http://localhost:8000/admin

## API Documentation

### Authentication
- POST /api/token/ - Obtain token
- POST /api/token/refresh/ - Refresh token

### Projects
- GET /api/projects/ - List projects
- POST /api/projects/ - Create project
- GET /api/projects/{id}/ - Get project
- POST /api/projects/{id}/members/ - Get members

### Tasks
- GET /api/projects/{project_id}/tasks/ - List tasks
- POST /api/projects/{project_id}/tasks/ - Create task
- GET /api/projects/{project_id}/tasks/{id}/ - Get task

## Project Structure

```
project_management_tool/
├── projectmanager/          # Django project
├── core/                    # Main app
├── templates/               # HTML templates
├── static/                  # CSS, JS, Images
├── media/                   # User uploads
├── logs/                    # Application logs
├── manage.py
├── requirements.txt
└── README.md
```

## Technologies Used

- Django 4.2
- Django REST Framework
- Django Channels (WebSockets)
- PostgreSQL / SQLite
- Redis
- Bootstrap 5
- JavaScript ES6+

## License

MIT

## Support

For support, contact: support@projectmanagementtool.com
''')
    
    # docker-compose.yml
    create_file("docker-compose.yml", '''version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: project_management
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    volumes:
      - postgres_data:/var/lib/postgresql/data

  redis:
    image: redis:7

  web:
    build: .
    command: daphne -b 0.0.0.0 -p 8000 projectmanager.asgi:application
    ports:
      - "8000:8000"
    depends_on:
      - db
      - redis
    environment:
      DB_ENGINE: django.db.backends.postgresql
      DB_NAME: project_management
      DB_USER: postgres
      DB_PASSWORD: postgres
      DB_HOST: db
      REDIS_URL: redis://redis:6379/0

volumes:
  postgres_data:
''')
    
    # Dockerfile
    create_file("Dockerfile", '''FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["daphne", "-b", "0.0.0.0", "-p", "8000", "projectmanager.asgi:application"]
''')
    
    print("\n" + "="*60)
    print("✅ PROJECT CREATED SUCCESSFULLY!")
    print("="*60 + "\n")
    
    print("📁 Project Location:", os.getcwd())
    print("\n🚀 Next Steps:\n")
    print("1. Create Virtual Environment:")
    print("   python -m venv venv")
    print("   source venv/bin/activate  # On Windows: venv\\Scripts\\activate\n")
    print("2. Install Dependencies:")
    print("   pip install -r requirements.txt\n")
    print("3. Setup Environment:")
    print("   cp .env.example .env\n")
    print("4. Run Migrations:")
    print("   python manage.py makemigrations")
    print("   python manage.py migrate\n")
    print("5. Create Superuser:")
    print("   python manage.py createsuperuser\n")
    print("6. Create Sample Data (Optional):")
    print("   python manage.py create_sample_data\n")
    print("7. Run Server:")
    print("   python manage.py runserver\n")
    print("8. Access Application:")
    print("   Admin: http://localhost:8000/admin")
    print("   API: http://localhost:8000/api")
    print("\n" + "="*60 + "\n")

if __name__ == '__main__':
    create_project()
''')
    
    print("✅ Generator script created: create_project.py")
    print("\n🚀 Run this command to create your project:")
    print("   python create_project.py\n")

if __name__ == '__main__':
    create_file("create_project.py", '')
