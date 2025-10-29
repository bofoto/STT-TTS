import os
import io
import tempfile
import numpy as np
import noisereduce as nr
import librosa
import soundfile as sf
from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

class RealtimeSTT:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.audio_buffer = []
    
    def add_chunk(self, audio_data):
        """오디오 청크를 버퍼에 추가"""
        print(f"📥 Buffering audio chunk: {len(audio_data)} bytes")
        self.audio_buffer.append(audio_data)
    
    def process_all(self, language="en"):
        """버퍼의 모든 오디오를 합쳐서 STT 처리"""
        if not self.audio_buffer:
            print("⚠️ No audio in buffer")
            return None
        
        try:
            from pydub import AudioSegment
            
            print(f"🔊 Processing {len(self.audio_buffer)} chunks...")
            
            # 모든 청크 합치기
            combined_segment = None
            for chunk in self.audio_buffer:
                segment = AudioSegment.from_file(io.BytesIO(chunk), format="webm")
                if combined_segment is None:
                    combined_segment = segment
                else:
                    combined_segment += segment
            
            print(f"✅ Combined audio: {len(combined_segment)}ms")
            
            # numpy 배열로 변환
            samples = np.array(combined_segment.get_array_of_samples())
            if combined_segment.channels == 2:
                samples = samples.reshape((-1, 2)).mean(axis=1)
            
            max_value = 2 ** (8 * combined_segment.sample_width - 1)
            samples = samples.astype(np.float32) / max_value
            
            # 노이즈 제거
            reduced_noise = nr.reduce_noise(y=samples, sr=combined_segment.frame_rate)
            print(f"✅ Noise reduced")
            
            # WAV로 변환
            output = io.BytesIO()
            sf.write(output, reduced_noise, combined_segment.frame_rate, format='WAV')
            output.seek(0)
            output.name = "audio.wav"
            
            # Whisper API 호출
            print(f"🔄 Calling Whisper API...")
            transcript = self.client.audio.transcriptions.create(
                model="whisper-1",
                file=output,
                language=language
            )
            print(f"✅ Whisper response: {transcript.text}")
            
            # 버퍼 초기화
            self.audio_buffer = []
            
            # JSON 형식으로 반환
            return {
                "text": transcript.text,
                "language": language,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            print(f"❌ STT Error: {e}")
            import traceback
            traceback.print_exc()
            self.audio_buffer = []
            return None
