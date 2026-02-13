from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('create-task/', views.create_task, name='create_task'),
    path('subjects/', views.subjects, name='subjects'),
    path('goals/', views.goals, name='goals'),
]
