import logging
import tempfile
import os
from typing import Optional

from django.conf import settings
from ..models import Answer
from .ai_engines import OllamaEngine, RAGEngine, OCREngine

logger = logging.getLogger(__name__)


class AIService:
    """Main AI service that orchestrates different AI engines"""
    
    def __init__(self):
        self.ollama = OllamaEngine()
        self.rag = RAGEngine()
        self.ocr = OCREngine()
    
    def get_response(self, user_message: str) -> str:
        """Get AI response for text message"""
        try:
            # First try to find answer in knowledge base
            answer = self._search_answer_base(user_message)
            if answer:
                return answer
            
            # If not found, use RAG or Ollama
            if settings.CHROMA_DB_PATH and os.path.exists(settings.CHROMA_DB_PATH):
                return self.rag.get_response(user_message)
            else:
                return self.ollama.chat(user_message)
                
        except Exception as e:
            logger.error(f"AI response error: {e}")
            return "抱歉，我的大腦暫時連線不穩，請稍後再試。"
    
    def process_image(self, image_id: str) -> str:
        """Process image and extract text/math formulas"""
        try:
            from .line_bot_service import LineBotService
            line_service = LineBotService()
            
            # Get image content from LINE
            image_content = line_service.get_content(image_id)
            if not image_content:
                return "抱歉，我無法取得圖片內容。"
            
            # Use OCR to extract text
            extracted_text = self.ocr.extract_from_bytes(image_content)
            if not extracted_text:
                return "抱歉，我無法辨識圖片中的內容，請確認圖片清晰度。"
            
            # Get AI response for extracted text
            prompt = f"這是一張圖片裡的數學題目，內容是：\n{extracted_text}\n\n請幫我解這一題。"
            return self.get_response(prompt)
            
        except Exception as e:
            logger.error(f"Image processing error: {e}")
            return "處理圖片時發生錯誤，請稍後再試。"
    
    def process_audio(self, audio_id: str) -> str:
        """Process audio and transcribe to text"""
        try:
            from .line_bot_service import LineBotService
            line_service = LineBotService()
            
            # Get audio content from LINE
            audio_content = line_service.get_content(audio_id)
            if not audio_content:
                return "抱歉，我無法取得音訊內容。"
            
            # Save audio to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".m4a") as tmp_file:
                tmp_file.write(audio_content)
                tmp_file_path = tmp_file.name
            
            try:
                # Transcribe audio
                transcribed_text = self._transcribe_audio(tmp_file_path)
                
                if not transcribed_text:
                    return "抱歉，我聽不清楚這段語音，請重新錄製。"
                
                # Get AI response for transcribed text
                return self.get_response(transcribed_text)
                
            finally:
                # Clean up temporary file
                if os.path.exists(tmp_file_path):
                    os.remove(tmp_file_path)
                    
        except Exception as e:
            logger.error(f"Audio processing error: {e}")
            return "處理音訊時發生錯誤，請稍後再試。"
    
    def _search_answer_base(self, user_message: str) -> Optional[str]:
        """Search answer database for matching Q&A"""
        try:
            answers = Answer.objects.filter(is_active=True)
            
            # Simple keyword matching
            for answer in answers:
                keywords = answer.keyword_list
                if any(keyword.lower() in user_message.lower() for keyword in keywords):
                    return answer.answer_text or answer.question
            
            return None
            
        except Exception as e:
            logger.error(f"Answer base search error: {e}")
            return None
    
    def _transcribe_audio(self, audio_file_path: str) -> Optional[str]:
        """Transcribe audio file to text"""
        try:
            import whisper
            
            model = whisper.load_model("base")
            result = model.transcribe(audio_file_path)
            return result.get("text", "")
            
        except ImportError:
            logger.error("Whisper not installed")
            return None
        except Exception as e:
            logger.error(f"Audio transcription error: {e}")
            return None