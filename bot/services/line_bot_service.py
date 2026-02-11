import requests
import logging
from django.conf import settings

logger = logging.getLogger(__name__)


class LineBotService:
    """LINE Bot service for handling API interactions"""
    
    def __init__(self):
        self.channel_access_token = settings.LINE_CHANNEL_ACCESS_TOKEN
        self.reply_api = "https://api.line.me/v2/bot/message/reply"
        self.push_api = "https://api.line.me/v2/bot/message/push"
        self.headers = {
            "Authorization": f"Bearer {self.channel_access_token}",
            "Content-Type": "application/json"
        }
    
    def reply_message(self, reply_token, text):
        """Reply to user message"""
        try:
            data = {
                "replyToken": reply_token,
                "messages": [
                    {
                        "type": "text",
                        "text": text
                    }
                ]
            }
            
            response = requests.post(self.reply_api, json=data, headers=self.headers)
            response.raise_for_status()
            
            logger.info(f"Reply sent successfully to replyToken: {reply_token}")
            return True
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to send reply: {e}")
            return False
    
    def push_message(self, user_id, text):
        """Push message to user"""
        try:
            data = {
                "to": user_id,
                "messages": [
                    {
                        "type": "text",
                        "text": text
                    }
                ]
            }
            
            response = requests.post(self.push_api, json=data, headers=self.headers)
            response.raise_for_status()
            
            logger.info(f"Push message sent to user: {user_id}")
            return True
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to push message: {e}")
            return False
    
    def get_content(self, message_id):
        """Get content (image/audio) from LINE"""
        try:
            url = f"https://api-data.line.me/v2/bot/message/{message_id}/content"
            response = requests.get(url, headers=self.headers, stream=True)
            response.raise_for_status()
            
            return response.content
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get content: {e}")
            return None