from scraper import PlaylistFetcher
from downloader import SongsDownloader


def main():
    # receber uma url do spotify
    url = input("Url da playlist: ")
    # url = 'https://open.spotify.com/playlist/7I0MGuvp8RDbmvkkw16JYr?si=JsysauZ6RSu_V2HI-Oq_aw'
    # validar
    if not url.startswith("https://open.spotify"):
        print("A URL não é do spotify, tente novamente!")
        return

    # salvar cada (nome,artista) em uma lista
    playlist_songs = PlaylistFetcher(url)
    print()
    print(f"Encontradas {len(playlist_songs)} musicas...")
    print()
    # baixar do youtube
    download_status = SongsDownloader(playlist_songs)
    if not download_status:
        print("Ocorreu um arro ao baixar a playlist")
        return

    print("Playlist baixada com sucesso! Verifique a pasta downloads!")
    return


if __name__ == "__main__":
    main()