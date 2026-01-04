import whisper
import os

def main():
    print("=== Audio Transcription CLI ===")
    
    # User input path audio
    audio_path = input("Masukkan path file audio (.wav/.mp3): ").strip()

    if not os.path.exists(audio_path):
        print(f"File tidak ditemukan: {audio_path}")
        return

    print("Loading model Whisper (base)...")
    model = whisper.load_model("base")
    
    print("Memproses audio, tunggu sebentar...")
    result = model.transcribe(audio_path)
    
    print("\n=== Transkripsi ===")
    print(result["text"])

if __name__ == "__main__":
    main()