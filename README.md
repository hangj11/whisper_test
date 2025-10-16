# 오디오 파일 텍스트 변환 앱

이 앱은 오디오 파일을 텍스트로 변환해주는 웹 애플리케이션입니다. OpenAI의 Whisper 모델을 사용하여 정확한 음성 인식을 제공합니다.

## 지원하는 파일 형식
- WAV (.wav)
- MP3 (.mp3)
- M4A (.m4a)

## 로컬에서 실행하기

1. 필요한 패키지 설치:
```bash
pip install -r requirements.txt
```

2. 앱 실행:
```bash
streamlit run 02_whisper.py
```

## 배포하기
이 앱은 Streamlit Cloud를 통해 쉽게 배포할 수 있습니다.
