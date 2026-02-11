from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.core.paginator import Paginator
from bot.models import Conversation, Answer, BugReport, UploadedFile
import csv
from datetime import datetime


@login_required
def home(request):
    """Dashboard home page"""
    stats = {
        'total_conversations': Conversation.objects.count(),
        'total_answers': Answer.objects.count(),
        'open_bugs': BugReport.objects.filter(status='open').count(),
        'recent_conversations': Conversation.objects.order_by('-created_at')[:10]
    }
    return render(request, 'dashboard/home.html', stats)


@login_required
def conversations(request):
    """View all conversations"""
    conversations_list = Conversation.objects.select_related('user_profile').order_by('-created_at')
    
    paginator = Paginator(conversations_list, 50)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'dashboard/conversations.html', {'page_obj': page_obj})


@login_required
def manage_answers(request):
    """Manage Q&A database"""
    answers = Answer.objects.all()
    
    return render(request, 'dashboard/manage_answers.html', {
        'answers': answers,
    })


@login_required
def export_answers(request):
    """Export answers to CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="answers_export.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['編號', '問題', '文字答案', '圖片連結', '影片連結', '關鍵字', '狀態'])
    
    for answer in Answer.objects.all():
        writer.writerow([
            answer.id,
            answer.question,
            answer.answer_text,
            answer.answer_image,
            answer.answer_video,
            answer.keywords,
            '啟用' if answer.is_active else '停用'
        ])
    
    return response


@login_required
def bug_reports(request):
    """View and manage bug reports"""
    bugs = BugReport.objects.select_related('user_profile').order_by('-created_at')
    
    return render(request, 'dashboard/bug_reports.html', {'bugs': bugs})


@login_required
def uploaded_files(request):
    """View uploaded files"""
    files = UploadedFile.objects.order_by('-uploaded_at')
    
    return render(request, 'dashboard/uploaded_files.html', {'files': files})