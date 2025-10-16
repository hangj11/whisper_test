# 🧾 주요 기능 요약
# 사용자가 .wav, .mp3, .m4a 형식의 오디오 파일을 업로드하면
# OpenAI Whisper 모델을 사용해 음성 내용을 텍스트로 변환
# 변환된 텍스트를 웹 페이지에 출력

import streamlit as st
import whisper
import tempfile
import os

def transcribe_audio(audio_file):
    model = whisper.load_model("base")
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(audio_file.name)[1]) as tmp_file:
        tmp_file.write(audio_file.getvalue())
        tmp_file_path = tmp_file.name

    print(f"Temporary file path: {tmp_file_path}")  # 디버깅용

    try:
        result = model.transcribe(tmp_file_path)
        return result["text"]
    finally:
        os.unlink(tmp_file_path)

st.title("mp3 오디오 파일 텍스트 변환 앱")

uploaded_file = st.file_uploader("오디오 파일을 업로드하세요", type=["wav", "mp3", "m4a"])

if uploaded_file is not None:
    st.audio(uploaded_file, format="audio/wav")
    
    if st.button("음성 인식 시작"):
        with st.spinner("음성을 인식하는 중..."):
            text = transcribe_audio(uploaded_file)
        st.write(text)