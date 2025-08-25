import whisper
import os

DATA_VIDEOS = "data/videos"
DATA_TRANSCRIPTS = "data/transcripts"


def transcribe_video(video_path: str, model_size="small"):
    os.makedirs(DATA_TRANSCRIPTS, exist_ok=True)

    model = whisper.load_model(model_size)  # "tiny", "base", "small", "medium", "large"
    result = model.transcribe(video_path, language="pt")

    filename = os.path.splitext(os.path.basename(video_path))[0]
    transcript_path = os.path.join(DATA_TRANSCRIPTS, f"{filename}.txt")

    with open(transcript_path, "w", encoding="utf-8") as f:
        f.write(result["text"])

    print(f"✅ Transcrição salva em {transcript_path}")


if __name__ == "__main__":
    # Pega o primeiro vídeo baixado como teste
    videos = os.listdir(DATA_VIDEOS)
    if videos:
        video_file = os.path.join(DATA_VIDEOS, videos[0])
        transcribe_video(video_file)
