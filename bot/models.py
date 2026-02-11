from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    line_user_id = models.CharField(max_length=255, unique=True)
    display_name = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.display_name} ({self.line_user_id})"


class Conversation(models.Model):
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    message = models.TextField()
    response = models.TextField()
    message_type = models.CharField(
        max_length=20,
        choices=[
            ('text', 'Text'),
            ('image', 'Image'),
            ('audio', 'Audio'),
        ],
        default='text'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user_profile}: {self.message[:50]}..."


class Answer(models.Model):
    question = models.CharField(max_length=255)
    answer_text = models.TextField(blank=True, null=True)
    answer_image = models.URLField(blank=True, null=True)
    answer_video = models.URLField(blank=True, null=True)
    keywords = models.TextField(blank=True, help_text="Keywords separated by commas")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.question

    @property
    def keyword_list(self):
        return [kw.strip() for kw in self.keywords.split(',') if kw.strip()]


class UploadedFile(models.Model):
    file = models.FileField(upload_to="uploads/")
    filename = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.filename


class BugReport(models.Model):
    user_profile = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('open', 'Open'),
            ('in_progress', 'In Progress'),
            ('resolved', 'Resolved'),
        ],
        default='open'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Bug from {self.user_profile}: {self.status}"