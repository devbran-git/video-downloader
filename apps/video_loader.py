import os
import yt_dlp
from utils.logger import save_log

VIDEO_FOLDER = "data/videos"
LOG_FILE = "data/videos/video_sources.json"
os.makedirs(VIDEO_FOLDER, exist_ok=True)


def download_video(youtube_url: str):
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "outtmpl": os.path.join(VIDEO_FOLDER, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": False,
        "merge_output_format": "mp4",
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(youtube_url, download=True)
        filename = os.path.join(VIDEO_FOLDER, f"{info['title']}.mp4")

    # salvar log
    save_log(
        LOG_FILE, {"url": youtube_url, "title": info.get("title"), "file": filename}
    )

    return filename


if __name__ == "__main__":
    url = input("Digite a URL do YouTube: ").strip()
    path = download_video(url)
    print(f"🎬 Vídeo salvo em: {path}")
