from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.login_view, name="login_view"),
    path("logout/", views.logout_view, name="logout_view"),
    path("register/", views.register, name="register"),
    path("add/", views.add_task, name="add_task"),
    path("edit/<int:task_id>/", views.edit_task, name="edit_task"),
    path("delete/<int:task_id>/", views.delete_task, name="delete_task"),
    path("toggle/<int:task_id>/", views.toggle_complete, name="toggle_complete"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path('pending/', views.pending_tasks, name='pending_tasks'),
    path('completed/', views.completed_tasks, name='completed_tasks'),
]