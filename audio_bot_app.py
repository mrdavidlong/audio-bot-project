import streamlit as st
import openai
from gtts import gTTS
import os
import time

# App setup and API configuration
# Whisper is used here for multilingual speech-to-text transcription.
openai.api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Voice Assistant Demo", layout="wide")
st.title("Voice Assistant Demo")
st.caption("Architecture: Chained Pipeline (Whisper transcription, GPT-4o response generation, and gTTS audio playback)")

# Sidebar controls
with st.sidebar:
    st.header("Assistant Settings")
    selected_model = st.selectbox("Response Model", ["gpt-4o", "gpt-4o-mini"])
    response_temperature = st.slider("Response Temperature", 0.0, 1.0, 0.3) # Lower values tend to be more deterministic.

# Audio capture
recorded_audio = st.audio_input("Record a question for the assistant")

if recorded_audio:
    # Speech-to-text stage
    request_start_time = time.time()
    with st.status("👂 Transcribing your audio...", expanded=True):
        # Persist the uploaded clip so it can be sent to the transcription API.
        with open("temp_input.wav", "wb") as f:
            f.write(recorded_audio.read())
        
        # Submit audio to Whisper for transcription.
        transcript_response = openai.audio.transcriptions.create(
            model="whisper-1", 
            file=open("temp_input.wav", "rb")
        )
        user_text = transcript_response.text
        st.write(f"**Transcribed input:** {user_text}")

    # Language model response stage
    with st.status("🧠 Generating a response...", expanded=True):
        response = openai.chat.completions.create(
            model=selected_model,
            messages=[
                {"role": "system", "content": "You are a professional assistant. Be concise."},
                {"role": "user", "content": user_text}
            ],
            temperature=response_temperature
        )
        ai_text = response.choices[-1].message.content
        st.write(f"**Assistant response:** {ai_text}")

    # Text-to-speech stage
    with st.status("🗣️ Creating spoken audio...", expanded=True):
        tts = gTTS(text=ai_text, lang='en')
        tts.save("ai_response.mp3")
        
        # TTFA measures the delay until the first playable audio is ready.
        ttfa = round(time.time() - request_start_time, 2)
        st.audio("ai_response.mp3", autoplay=True)

    # Performance summary
    st.divider()
    col1, col2, col3 = st.columns(3)
    col1.metric("Measured TTFA", f"{ttfa}s")
