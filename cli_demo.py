import sys
import os
from transcriber import SpeechRecognizer

def main():
    print("=" * 70)
    print("🎙️ SPEECH-TO-TEXT SYSTEM - CLI SHOWCASE")
    print("=" * 70)

    # Validate command-line arguments
    if len(sys.argv) < 2:
        print("\nUsage: python cli_demo.py <path_to_audio_file.wav>")
        print("Please provide a .wav or .mp3 file to transcribe.")
        sys.exit(1)

    audio_path = sys.argv[1]
    if not os.path.exists(audio_path):
        print(f"\nError: File '{audio_path}' not found.")
        sys.exit(1)

    print(f"\n[INPUT AUDIO]: {audio_path}")
    print("-" * 70)

    print("\nLoading AI Model and processing audio... (this may take a moment)")
    engine = SpeechRecognizer()
    
    transcription = engine.transcribe(audio_path)

    print("\n[TRANSCRIPTION RESULT]")
    print(transcription)
    print("=" * 70)

if __name__ == "__main__":
    main()