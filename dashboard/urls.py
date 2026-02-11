from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='dashboard/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.home, name='home'),
    path('conversations/', views.conversations, name='conversations'),
    path('answers/', views.manage_answers, name='manage_answers'),
    path('answers/export/', views.export_answers, name='export_answers'),
    path('bugs/', views.bug_reports, name='bug_reports'),
    path('files/', views.uploaded_files, name='uploaded_files'),
]