import os
import yt_dlp
from utils.logger import save_log

AUDIO_FOLDER = "data/audio"
LOG_FILE = "data/audio/audio_sources.json"
os.makedirs(AUDIO_FOLDER, exist_ok=True)


def download_audio(youtube_url: str):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(AUDIO_FOLDER, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": False,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(youtube_url, download=True)
        filename = os.path.splitext(ydl.prepare_filename(info))[0] + ".mp3"

    # salvar log
    save_log(
        LOG_FILE, {"url": youtube_url, "title": info.get("title"), "file": filename}
    )

    return filename


if __name__ == "__main__":
    url = input("Digite a URL do YouTube: ").strip()
    path = download_audio(url)
    print(f"🎵 Áudio salvo em: {path}")
