from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from lxml import html
import requests
import time


def page_loader(url: str):
    tracks = []

    def handle_response(response):
        # O interceptador de JSON continua o mesmo
        if "https://api-partner.spotify.com" in response.url:
            try:
                data = response.json()
                # Navegação no JSON do Spotify (GraphQL)
                items = data.get("data", {}).get("playlistV2", {}).get("content", {}).get("items", [])
                
                for item in items:
                    data_v2 = item.get("itemV2", {}).get("data", {})
                    name = data_v2.get("name")
                    artists = [a["profile"]["name"] for a in data_v2.get("artists", {}).get("items", [])]
                    
                    if name and artists:
                        tracks.append(f"{name} - {', '.join(artists)}")
            except:
                pass

    with sync_playwright() as p:
        # No Mac, o Chromium as vezes precisa de user-agent para não ser bloqueado
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36")
        page = context.new_page()
        
        page.on("response", handle_response)
        page.goto(url, wait_until="networkidle")

        print("[Scraper] Rolando a página para carregar todas as músicas...")
        
        last_count = 0
        no_change_count = 0
        playlist_name = page.locator('h1[data-encore-id="text"]').first.inner_text()
       
        while no_change_count < 10:
            page.mouse.wheel(0, 5000)
            page.wait_for_timeout(1500)
            
            current_count = len(tracks)
            if current_count > last_count:
                print(f"[Scraper] Músicas encontradas: {current_count}...")
                last_count = current_count
                no_change_count = 0
            else:
                no_change_count += 1
                page.keyboard.press("End")

        browser.close()

    final_tracks = list(dict.fromkeys(tracks))
    print(f"[Scraper] Concluído! Total de músicas únicas: {len(final_tracks)}")
    return playlist_name, final_tracks



def PlaylistFetcher(url: str):
    print("[Scraper] Obtendo músicas, isso pode demorar...")
    
    try:
        res = requests.get(url)
        res.raise_for_status()

        return page_loader(url)
    
    except Exception as e:
        print(e)