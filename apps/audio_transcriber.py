import os
import whisper
from tqdm import tqdm  # barra de progresso

AUDIO_FOLDER = "data/audio"
TRANSCRIPTS_FOLDER = "data/transcripts"
os.makedirs(TRANSCRIPTS_FOLDER, exist_ok=True)

WHISPER_MODEL_NAME = "small"  # ou "base", "medium", "large"


def transcribe_audio(audio_path: str, model):
    """
    Recebe um arquivo de áudio e retorna o texto transcrito.
    """
    print(f"\n🎙️ Transcrevendo: {audio_path}")
    result = model.transcribe(audio_path, language="pt")
    text = result.get("text", "").strip()
    return text


def save_transcript(text: str, audio_file: str):
    """
    Salva a transcrição como .txt na pasta transcripts.
    """
    base_name = os.path.splitext(os.path.basename(audio_file))[0]
    txt_path = os.path.join(TRANSCRIPTS_FOLDER, f"{base_name}.txt")
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)
    return txt_path


def main():
    # Carregar modelo Whisper
    print(f"📦 Carregando modelo Whisper: {WHISPER_MODEL_NAME} ...")
    model = whisper.load_model(WHISPER_MODEL_NAME)

    # Listar arquivos de áudio
    audio_files = [
        f
        for f in os.listdir(AUDIO_FOLDER)
        if f.lower().endswith((".mp3", ".wav", ".m4a"))
    ]

    if not audio_files:
        print("⚠️ Nenhum arquivo de áudio encontrado em data/audio/")
        return

    # Processar com barra de progresso
    for file in tqdm(audio_files, desc="🔊 Processando áudios", unit="arquivo"):
        audio_path = os.path.join(AUDIO_FOLDER, file)
        transcript_path = os.path.join(
            TRANSCRIPTS_FOLDER, os.path.splitext(file)[0] + ".txt"
        )

        if os.path.exists(transcript_path):
            tqdm.write(f"✅ Transcrição já existe: {transcript_path}")
            continue

        text = transcribe_audio(audio_path, model)
        txt_file = save_transcript(text, audio_path)
        tqdm.write(f"📝 Transcrição salva em: {txt_file}")


if __name__ == "__main__":
    main()
