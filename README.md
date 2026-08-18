# 🎙️ AI Speech Recognition System (Speech-to-Text)

A functional, end-to-end automatic speech recognition (ASR) tool built with Python, Hugging Face Transformers, and Streamlit. This application utilizes OpenAI's `whisper-small` model to accurately [...]

## 🔗 Live Demo

You can access the hosted Streamlit app here:

https://speech-recognitin-system-cowqwow9kvznwpfgc4y8mw.streamlit.app/

## 🚀 Features
- **Zero-Shot Transcription:** Leverages state-of-the-art sequence-to-sequence transformer architecture for highly accurate text generation.
- **Dual Interfaces:** Features a standalone Command-Line script and an interactive Streamlit web dashboard.
- **Format Support:** Processes standard audio formats including `.wav`, `.mp3`, and `.flac`.

## 🛠️ Tech Stack
- **AI/NLP Framework:** Hugging Face Transformers, PyTorch
- **Model:** `openai/whisper-small`
- **Frontend:** Streamlit

## 💻 Usage

**Running the CLI Showcase:**
```bash
python cli_demo.py sample_audio.wav

```