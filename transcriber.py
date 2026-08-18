import torch
import warnings
from transformers import pipeline
from transformers.utils import logging

# Suppress the wall of experimental/deprecation warnings from Hugging Face
logging.set_verbosity_error()
warnings.filterwarnings("ignore")

class SpeechRecognizer:
    def __init__(self, model_name: str = "openai/whisper-small"):
        """
        Initializes the automatic speech recognition pipeline using OpenAI's Whisper.
        """
        self.device = "cuda:0" if torch.cuda.is_available() else "cpu"
        
        self.pipe = pipeline(
            "automatic-speech-recognition",
            model=model_name,
            device=self.device,
            chunk_length_s=30,
            # Explicitly tell the model to transcribe to prevent language detection warnings
            generate_kwargs={"task": "transcribe"} 
        )

    def transcribe(self, audio_source: str) -> str:
        """
        Transcribes the given audio file path into text.
        """
        try:
            result = self.pipe(audio_source, return_timestamps=True)
            return result["text"].strip()
        except Exception as e:
            return f"Error processing audio: {str(e)}"