import streamlit as st
import os
from transcriber import SpeechRecognizer

# Page Configuration
st.set_page_config(page_title="Speech Recognition AI", page_icon="🎙️", layout="centered")

st.markdown("<h1 style='text-align: center;'>🎙️ Speech-to-Text Transcriber</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Powered by OpenAI Whisper & Hugging Face Transformers</p>", unsafe_allow_html=True)

# Cache model loading to prevent reloading on every UI click
@st.cache_resource
def load_model():
    return SpeechRecognizer()

with st.spinner("Initializing Transformer model..."):
    recognizer = load_model()

st.divider()

# File Uploader
uploaded_file = st.file_uploader("Upload an audio clip (.wav, .mp3, .flac)", type=["wav", "mp3", "flac"])

if uploaded_file is not None:
    # Playable audio widget
    st.audio(uploaded_file, format=f'audio/{uploaded_file.name.split(".")[-1]}')
    
    if st.button("Transcribe Audio", type="primary", use_container_width=True):
        with st.spinner("Analyzing and transcribing..."):
            # Save file temporarily for the pipeline
            temp_path = f"temp_{uploaded_file.name}"
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
                
            transcription = recognizer.transcribe(temp_path)
            
            st.success("Transcription Complete!")
            st.write("### Result:")
            st.info(transcription)
            
            # Clean up
            os.remove(temp_path)
else:
    st.info("Please upload an audio file to begin.")