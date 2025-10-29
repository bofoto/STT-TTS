# TTS Service (OpenAI TTS)

OpenAI TTS API를 사용한 텍스트-음성 변환 서비스

## 설정

- **모델**: tts-1
- **음성**: nova
- **포맷**: opus (ogg)

## 설치

```bash
pip install -r requirements.txt
```

## 환경 설정

1. `.env` 파일 생성:
```bash
copy .env.example .env
```

2. `.env` 파일에 OpenAI API 키 입력

## 실행

```bash
python tts_api.py
```

서버: http://localhost:9000

## API 사용

### POST /api/tts/speak

**요청:**
```bash
curl -X POST "http://localhost:9000/api/tts/speak" \
  -H "Content-Type: application/json" \
  -d '{"text": "Set chamber pressure to 5 torr"}'
```

**Swagger UI:**
http://localhost:9000/docs

**응답:**
```json
{
  "audio": "base64_encoded_audio_data...",
  "format": "ogg",
  "text": "Set chamber pressure to 5 torr"
}
```

**브라우저에서 재생:**
```javascript
const audioData = `data:audio/ogg;base64,${response.audio}`;
const audio = new Audio(audioData);
audio.play();
```

## 테스트

1. 서버 실행
2. http://localhost:9000/docs 접속
3. POST /api/tts/speak 테스트
4. 텍스트 입력 후 Execute
5. Download file로 오디오 다운로드


# STT Service (Whisper-1)

OpenAI Whisper-1 모델을 사용한 음성-텍스트 변환 서비스

## 설치

```bash
pip install -r requirements.txt
```

## 설정

1. `.env` 파일 생성:
```bash
copy .env.example .env
```

2. `.env` 파일에 OpenAI API 키 입력

## 실행

### 1. 기본 STT (파일 업로드)
```bash
python main.py
```

### 2. 실시간 STT V2 (WAV 변환 - 추천)
```bash
python websocket_server.py
```
서버: http://localhost:8000  
클라이언트: `client_test.html`

**특징:**
- 청크를 WAV로 변환 후 합침
- 문맥 유지, 정확도 높음
- 안정적

### 3. 실시간 STT V1 (개별 청크 처리)
```bash
python websocket_server_v1.py
```
서버: http://localhost:8001  
클라이언트: `client_test_v1.html`

**특징:**
- 각 청크를 독립적으로 처리
- 문장이 끊길 수 있음
- 즉시 처리

## 사용법

### 실시간 STT 테스트

1. 서버 실행:
```bash
python websocket_server.py
```

2. 브라우저에서 `client_test.html` 열기

3. "녹음 시작" 버튼 클릭

4. 3초마다 자동으로 STT 처리되어 결과 표시

### WebSocket API

**연결:** `ws://localhost:8000/ws/transcribe`

**오디오 전송:** Binary (WebM 형식)

**처리 요청:**
```json
{
  "action": "process",
  "language": "en"
}
```

**응답:**
```json
{
  "type": "transcription",
  "text": "변환된 텍스트"
}
```

### 기본 API (POST)

**요청:**
```bash
curl -X POST "http://localhost:8000/transcribe" \
  -F "file=@audio.webm" \
  -F "language=en"
```

**지원 형식:**  webm

**지원 언어:** en (영어), ko (한국어) 등
