from django.db import models
from django.contrib.auth.models import User

class Subject(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Goal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    target_hours = models.IntegerField()

    def __str__(self):
        return self.title


class Task(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    deadline = models.DateField()
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class StudySession(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    duration = models.IntegerField(help_text="Duration in minutes")
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.task.title} - {self.duration} mins"
