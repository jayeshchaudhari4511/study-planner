from django.contrib import admin
from .models import Subject, Task, StudySession, Goal


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'user')


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'deadline', 'is_completed')
    list_filter = ('is_completed', 'deadline')


@admin.register(StudySession)
class StudySessionAdmin(admin.ModelAdmin):
    list_display = ('task', 'duration', 'date')


@admin.register(Goal)
class GoalAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'target_hours')
