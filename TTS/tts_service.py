import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class TTSService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "tts-1"
        self.voice = "nova"
        self.response_format = "opus"
    
    def text_to_speech(self, text: str) -> str:
        """
        텍스트를 음성으로 변환 (Base64 인코딩)
        
        Args:
            text: 변환할 텍스트
        
        Returns:
            str: Base64 인코딩된 오디오 데이터
        """
        try:
            print(f"🔊 Converting text to speech: {text[:50]}...")
            
            response = self.client.audio.speech.create(
                model=self.model,
                voice=self.voice,
                input=text,
                response_format=self.response_format
            )
            
            # Base64 인코딩
            audio_base64 = base64.b64encode(response.content).decode('utf-8')
            
            print(f"✅ TTS conversion successful (Base64 encoded)")
            return audio_base64
        
        except Exception as e:
            print(f"❌ TTS Error: {e}")
            raise
