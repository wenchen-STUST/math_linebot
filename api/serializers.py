from rest_framework import serializers
from bot.models import UserProfile, Conversation, Answer, BugReport


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'line_user_id', 'display_name', 'created_at']


class ConversationSerializer(serializers.ModelSerializer):
    user_profile = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = Conversation
        fields = ['id', 'user_profile', 'message', 'response', 'message_type', 'created_at']


class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answer
        fields = ['id', 'question', 'answer_text', 'answer_image', 'answer_video', 
                  'keywords', 'is_active', 'created_at', 'updated_at']


class BugReportSerializer(serializers.ModelSerializer):
    user_profile = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = BugReport
        fields = ['id', 'user_profile', 'description', 'status', 'created_at', 'updated_at']


class ChatRequestSerializer(serializers.Serializer):
    message = serializers.CharField(max_length=2000)
    user_id = serializers.CharField(max_length=255)


class ChatResponseSerializer(serializers.Serializer):
    response = serializers.CharField()
    response_type = serializers.CharField(default='text')