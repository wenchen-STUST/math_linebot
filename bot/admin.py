from django.contrib import admin
from .models import UserProfile, Conversation, Answer, UploadedFile, BugReport


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'display_name', 'line_user_id', 'created_at']
    search_fields = ['display_name', 'line_user_id']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['user_profile', 'message_type', 'created_at']
    list_filter = ['message_type', 'created_at']
    search_fields = ['message', 'response']
    readonly_fields = ['created_at']


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['question', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['question', 'keywords']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ['filename', 'uploaded_at']
    readonly_fields = ['uploaded_at']


@admin.register(BugReport)
class BugReportAdmin(admin.ModelAdmin):
    list_display = ['user_profile', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['description']
    readonly_fields = ['created_at', 'updated_at']