from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'users', views.UserProfileViewSet)
router.register(r'conversations', views.ConversationViewSet)
router.register(r'answers', views.AnswerViewSet)
router.register(r'bugs', views.BugReportViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('chat/', views.chat_api, name='api_chat'),
    path('search/', views.search_answers, name='api_search'),
    path('stats/', views.stats_api, name='api_stats'),
]