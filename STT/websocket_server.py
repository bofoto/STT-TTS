import asyncio
import json
import requests
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from realtime_stt import RealtimeSTT

app = FastAPI(title="Realtime STT Service")

# 내부 모듈 API URL (나중에 설정)
INTERNAL_API_URL = "http://localhost:????/api/???"  # TODO: 실제 URL로 변경

@app.websocket("/ws/transcribe")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("✅ WebSocket connected")
    stt = RealtimeSTT()
    
    try:
        while True:
            data = await websocket.receive()
            
            if "bytes" in data:
                audio_chunk = data["bytes"]
                print(f"📥 Received audio chunk: {len(audio_chunk)} bytes")
                
                # 버퍼에 추가
                stt.add_chunk(audio_chunk)
            
            elif "text" in data:
                message = json.loads(data["text"])
                print(f"📨 Received message: {message}")
                
                if message.get("action") == "stop":
                    # 녹음 종료 - STT 처리
                    language = message.get("language", "en")
                    result = stt.process_all(language)
                    
                    if result:
                        print(f"✅ Transcription result: {result}")
                        
                        # 내부 모듈로 전송
                        try:
                            # response = requests.post(INTERNAL_API_URL, json=result, timeout=5)
                            # print(f"📤 Sent to internal module: {response.status_code}")
                            print(f"📤 Would send to internal module: {result}")
                        except Exception as e:
                            print(f"⚠️ Failed to send to internal module: {e}")
                        
                        # 클라이언트에도 전송 (테스트용)
                        await websocket.send_json({
                            "type": "transcription",
                            "data": result
                        })
                
                elif message.get("action") == "ping":
                    await websocket.send_json({"type": "pong"})
    
    except WebSocketDisconnect:
        print("❌ Client disconnected")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

@app.get("/")
async def root():
    return {"message": "Realtime STT Service is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
