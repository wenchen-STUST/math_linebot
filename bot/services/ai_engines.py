import os
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class OllamaEngine:
    """Ollama AI chat engine"""
    
    def __init__(self):
        self.api_url = getattr(__import__('django.conf', fromlist=['settings']).settings, 'OLLAMA_API_URL', 'http://localhost:11434')
        self.model = "llama3"
    
    def chat(self, prompt: str) -> Optional[str]:
        """Chat with Ollama model"""
        try:
            import requests
            
            data = {
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
            
            response = requests.post(f"{self.api_url}/api/generate", json=data)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "")
            
        except Exception as e:
            logger.error(f"Ollama chat error: {e}")
            return None


class RAGEngine:
    """Retrieval-Augmented Generation engine"""
    
    def __init__(self):
        self.db_path = getattr(__import__('django.conf', fromlist=['settings']).settings, 'CHROMA_DB_PATH', 'chroma_db')
        self._vectorstore = None
        self._llm = None
    
    def _get_vectorstore(self):
        """Lazy load vector store"""
        if self._vectorstore is None:
            try:
                from langchain_chroma import Chroma
                from langchain_ollama import OllamaEmbeddings
                
                embedding_function = OllamaEmbeddings(model="nomic-embed-text")
                self._vectorstore = Chroma(
                    persist_directory=self.db_path,
                    embedding_function=embedding_function
                )
            except ImportError:
                logger.error("ChromaDB dependencies not installed")
                return None
        
        return self._vectorstore
    
    def _get_llm(self):
        """Lazy load LLM"""
        if self._llm is None:
            try:
                from langchain_ollama import ChatOllama
                
                self._llm = ChatOllama(
                    model="llama3",
                    temperature=0.7,
                )
            except ImportError:
                logger.error("LangChain dependencies not installed")
                return None
        
        return self._llm
    
    def get_response(self, user_input: str) -> Optional[str]:
        """Get RAG response"""
        try:
            vectorstore = self._get_vectorstore()
            llm = self._get_llm()
            
            if not vectorstore or not llm:
                return self._fallback_response(user_input)
            
            from langchain_core.prompts import ChatPromptTemplate
            from langchain_core.output_parsers import StrOutputParser
            from langchain_core.runnables import RunnablePassthrough
            
            retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
            
            def format_docs(docs):
                return "\n\n".join(doc.page_content for doc in docs)
            
            template = """
            你是只會說[繁體中文]的微積分實驗室的智慧助教。
            
            回答規則：
            1. **語言**：無論參考資料是中文還是英文，你**必須使用「繁體中文」**回答。
            2. **連結**：如果【參考資料】裡有附上 URL，請務必提供給學生；如果沒有，請不要自己編造連結。
            3. **誠實原則**：如果你使用了自己的知識回答，請以教學者的口吻引導學生，不要胡亂編造數學公式。
            
            【參考資料】：
            {context}
            
            【學生問題】：
            {question}
            
            請開始回答：
            """
            
            prompt = ChatPromptTemplate.from_template(template)
            
            rag_chain = (
                {
                    "context": retriever | format_docs,
                    "question": RunnablePassthrough()
                }
                | prompt
                | llm
                | StrOutputParser()
            )
            
            return rag_chain.invoke(user_input)
            
        except Exception as e:
            logger.error(f"RAG response error: {e}")
            return self._fallback_response(user_input)
    
    def _fallback_response(self, user_input: str) -> str:
        """Fallback to simple Ollama chat when RAG fails"""
        ollama = OllamaEngine()
        response = ollama.chat(user_input)
        return response or "抱歉，我暫時無法回答這個問題。"


class OCREngine:
    """OCR engine for text extraction from images"""
    
    def __init__(self):
        self._model = None
    
    def _get_model(self):
        """Lazy load OCR model"""
        if self._model is None:
            try:
                from rapid_latex_ocr import LaTeXOCR
                self._model = LaTeXOCR()
            except ImportError:
                logger.error("RapidLaTeXOCR not installed")
                return None
        
        return self._model
    
    def extract_from_bytes(self, image_bytes: bytes) -> Optional[str]:
        """Extract text from image bytes"""
        try:
            model = self._get_model()
            if not model:
                return None
            
            result, confidence = model(image_bytes)
            return result
            
        except Exception as e:
            logger.error(f"OCR extraction error: {e}")
            return None