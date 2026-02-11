from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Q

from bot.models import UserProfile, Conversation, Answer, BugReport
from bot.services import AIService
from .serializers import (
    UserProfileSerializer, ConversationSerializer, AnswerSerializer, 
    BugReportSerializer, ChatRequestSerializer, ChatResponseSerializer
)


class UserProfileViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer


class ConversationViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Conversation.objects.select_related('user_profile').all()
    serializer_class = ConversationSerializer
    filterset_fields = ['user_profile', 'message_type']
    search_fields = ['message', 'response']
    ordering_fields = ['created_at']
    ordering = ['-created_at']


class AnswerViewSet(viewsets.ModelViewSet):
    queryset = Answer.objects.all()
    serializer_class = AnswerSerializer
    filterset_fields = ['is_active']
    search_fields = ['question', 'keywords', 'answer_text']
    
    def perform_create(self, serializer):
        serializer.save()
    
    def perform_update(self, serializer):
        serializer.save()


class BugReportViewSet(viewsets.ModelViewSet):
    queryset = BugReport.objects.select_related('user_profile').all()
    serializer_class = BugReportSerializer
    filterset_fields = ['status']
    search_fields = ['description']
    ordering = ['-created_at']


@api_view(['POST'])
@permission_classes([AllowAny])
def chat_api(request):
    """Chat API for external use"""
    serializer = ChatRequestSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    message = serializer.validated_data['message']
    user_id = serializer.validated_data['user_id']
    
    try:
        # Get or create user profile
        user_profile, _ = UserProfile.objects.get_or_create(
            line_user_id=user_id,
            defaults={'display_name': f'User_{user_id[:8]}'}
        )
        
        # Get AI response
        ai_service = AIService()
        response_text = ai_service.get_response(message)
        
        # Save conversation
        Conversation.objects.create(
            user_profile=user_profile,
            message=message,
            response=response_text,
            message_type='text'
        )
        
        # Return response
        response_data = {
            'response': response_text,
            'response_type': 'text'
        }
        response_serializer = ChatResponseSerializer(response_data)
        
        return Response(response_serializer.data)
        
    except Exception as e:
        return Response(
            {'error': f'Chat error: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def search_answers(request):
    """Search answers by keyword"""
    query = request.GET.get('q', '')
    
    if not query:
        return Response({'error': 'Query parameter "q" is required'}, 
                       status=status.HTTP_400_BAD_REQUEST)
    
    answers = Answer.objects.filter(
        Q(is_active=True) &
        (Q(question__icontains=query) | 
         Q(keywords__icontains=query) | 
         Q(answer_text__icontains=query))
    )
    
    serializer = AnswerSerializer(answers, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def stats_api(request):
    """Get basic statistics"""
    from django.utils import timezone
    from datetime import timedelta
    
    today = timezone.now().date()
    last_7_days = today - timedelta(days=7)
    
    stats = {
        'total_conversations': Conversation.objects.count(),
        'conversations_today': Conversation.objects.filter(
            created_at__date=today
        ).count(),
        'conversations_last_7_days': Conversation.objects.filter(
            created_at__date__gte=last_7_days
        ).count(),
        'total_answers': Answer.objects.count(),
        'active_answers': Answer.objects.filter(is_active=True).count(),
        'open_bugs': BugReport.objects.filter(status='open').count(),
        'total_users': UserProfile.objects.count(),
    }
    
    return Response(stats)