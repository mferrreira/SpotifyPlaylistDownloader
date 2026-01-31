from scraper import PlaylistFetcher
from downloader import SongsDownloader


def main():
    url = input("Url da playlist: ")

    if not url.startswith("https://open.spotify"):
        print("A URL não é do spotify, tente novamente!")
        return

    playlist_name, playlist_songs = PlaylistFetcher(url)

    print()
    print(f"Encontradas {len(playlist_songs)} musicas...")
    print()

    download_status = SongsDownloader(playlist_name, playlist_songs)

    if not download_status:
        print("Ocorreu um arro ao baixar a playlist")
        return

    print("Playlist baixada com sucesso! Verifique a pasta downloads!")
    return

if __name__ == "__main__":
    main()