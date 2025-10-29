from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from tts_service import TTSService
# 음성파일 리턴시
# from tts_test import TTSService

app = FastAPI(title="TTS API Service")
tts = TTSService()

class TTSRequest(BaseModel):
    text: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "text": "우리는 5nm 공정에서 수율 문제와 정렬 불량을 겪었습니다"
            }
        }

@app.post("/api/tts/speak")
async def text_to_speech(request: TTSRequest):
    """
    텍스트를 음성으로 변환 (Base64 인코딩)
    
    Args:
        text: 변환할 텍스트
    
    Returns:
        JSON: {
            "audio": "base64 인코딩된 오디오",
            "format": "ogg",
            "text": "원본 텍스트"
        }
    """
    try:
        audio_data = tts.text_to_speech(request.text)
        
        # base64 인코딩된 오디오 리턴 JSON포멧
        return JSONResponse(content={
            "audio": audio_data,  
            "format": "ogg",
            "text": request.text
        })
    
        # 테스트용 코드 음성파일 리턴
        # return Response(
        #     content=audio_data,
        #     media_type="audio/ogg",
        #     headers={
        #         "Content-Disposition": "attachment; filename=speech.ogg"
        #     }
        # )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {
        "service": "TTS API",
        "status": "running",
        "model": "tts-1",
        "voice": "nova",
        "format": "opus (ogg)",
        "endpoints": {
            "POST /api/tts/speak": "텍스트를 음성으로 변환"
        }
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000)
