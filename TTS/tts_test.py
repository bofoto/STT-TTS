import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class TTSService:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "tts-1"
        self.voice = "nova"
        self.response_format = "opus"
    
    def text_to_speech(self, text: str) -> bytes:
        """
        텍스트를 음성으로 변환
        
        Args:
            text: 변환할 텍스트
        
        Returns:
            bytes: 오디오 데이터 (opus/ogg)
        """
        try:
            print(f"🔊 Converting text to speech: {text[:50]}...")
            
            response = self.client.audio.speech.create(
                model=self.model,
                voice=self.voice,
                input=text,
                response_format=self.response_format
            )
            
            print(f"✅ TTS conversion successful")
            return response.content
        
        except Exception as e:
            print(f"❌ TTS Error: {e}")
            raise
