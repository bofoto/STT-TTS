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
