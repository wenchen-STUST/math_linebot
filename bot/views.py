from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json
import hmac
import hashlib
import base64
import logging

from .models import UserProfile, Conversation
from .services import LineBotService, AIService

logger = logging.getLogger(__name__)


def verify_signature(body, signature, secret):
    """Verify LINE webhook signature"""
    mac = hmac.new(secret.encode(), body, hashlib.sha256).digest()
    return hmac.compare_digest(base64.b64encode(mac).decode(), signature)


@csrf_exempt
@require_http_methods(["POST"])
def webhook(request):
    """LINE Bot webhook endpoint"""
    try:
        body = request.body
        signature = request.headers.get('x-line-signature', '')
        secret = 'your-line-channel-secret'  # Get from settings
        
        if not verify_signature(body, signature, secret):
            logger.warning("Invalid signature")
            return JsonResponse({'status': 'error'}, status=400)
        
        data = json.loads(body)
        events = data.get('events', [])
        
        for event in events:
            if event['type'] == 'message':
                handle_message(event)
        
        return JsonResponse({'status': 'ok'})
    
    except Exception as e:
        logger.error(f"Webhook error: {e}")
        return JsonResponse({'status': 'error'}, status=500)


def handle_message(event):
    """Handle incoming message"""
    try:
        line_service = LineBotService()
        ai_service = AIService()
        
        user_id = event['source']['userId']
        message_type = event['message']['type']
        
        # Get or create user profile
        user_profile, _ = UserProfile.objects.get_or_create(
            line_user_id=user_id,
            defaults={'display_name': f'User_{user_id[:8]}'}
        )
        
        # Process message based on type
        if message_type == 'text':
            user_message = event['message']['text']
            response_text = ai_service.get_response(user_message)
            
        elif message_type == 'image':
            image_id = event['message']['id']
            response_text = ai_service.process_image(image_id)
            
        elif message_type == 'audio':
            audio_id = event['message']['id']
            response_text = ai_service.process_audio(audio_id)
        
        else:
            response_text = "抱歉，我還不支援這種類型的訊息。"
        
        # Save conversation
        Conversation.objects.create(
            user_profile=user_profile,
            message=event['message'].get('text', ''),
            response=response_text,
            message_type=message_type
        )
        
        # Send reply
        line_service.reply_message(event['replyToken'], response_text)
        
    except Exception as e:
        logger.error(f"Message handling error: {e}")


def health_check(request):
    """Health check endpoint"""
    return JsonResponse({'status': 'healthy'})