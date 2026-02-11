from django.urls import path
from . import views

urlpatterns = [
    path('webhook/', views.webhook, name='bot_webhook'),
    path('health/', views.health_check, name='bot_health'),
]