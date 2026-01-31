from yt_dlp import YoutubeDL
import time
import random
import os

def fetch_links(songs: list):
    song_links = []
    ydl_opts = {
        "quiet": True,
        "skip_download": True,
        "default_search": "ytsearch1",
        "noplaylist": True,
        "extract_flat": True,
    }

    print(f"[Downloader] Buscando links de {len(songs)} músicas, aguarde.")

    with YoutubeDL(ydl_opts) as ytdl:
        for song_name in songs:
            info = ytdl.extract_info(f"ytsearch1:{song_name} traducao", download=False)
            if "entries" in info and info["entries"]:
                link = info["entries"][0].get("url")
                song_links.append(link)

    time.sleep(random.uniform(2, 5))

    return song_links

def download(playlist_name, song_links: list):
    base_path = os.path.abspath("./downloads")
    os.makedirs(base_path, exist_ok=True)
    
    cookie_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cookies.txt")

    ydl_opts = {
        #"extractor_args": {"youtube": {}},
        "format": "bestaudio[ext=m4a]/bestaudio/best",
        "outtmpl": f"{base_path}/{playlist_name}/%(title)s.%(ext)s",
        "cookiefile": cookie_path,
        "ignoreerrors": True,
        
        "allow_unplayable_formats": True,
        "check_formats": False, 
        
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "m4a",
            },
            {"key": "EmbedThumbnail"},
            {"key": "FFmpegMetadata"},
        ],
    }

    try:
        with YoutubeDL(ydl_opts) as ytdl:
            ytdl.download(song_links)
        return True
    except Exception as e:
        print(f"Erro no download: {e}")
        return False
    
def SongsDownloader(playlist_name, songs: list):
    print("[Download] Preparando para baixar músicas, isso pode demorar mais ainda...")
    song_links = fetch_links(songs)
    return download(playlist_name, song_links)