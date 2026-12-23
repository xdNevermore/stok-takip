import os
import requests
from playwright.sync_api import sync_playwright

URL = "https://www.trendyol.com/naturalitter/bio-plant-cat-litter-tofu-kokusuz-pelet-kedi-kumu-6-x-2-5-kg-p-1260664793"
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

def telegram_bildirim_gonder(mesaj):
    api_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {"chat_id": TELEGRAM_CHAT_ID, "text": mesaj}
    requests.post(api_url, data=payload, timeout=10)

def stok_kontrol():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            locale="tr-TR",
            viewport={"width": 1280, "height": 720}
        )
        page = context.new_page()
        try:
            page.goto(URL, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(3000)

            # Amazon'da "Sepete Ekle" butonu görünürse ürün stoktadır
            sepete_ekle = page.locator("#add-to-cart-button")
            if sepete_ekle.is_visible():
                fiyat_el = page.locator(".a-price .a-offscreen").first
                fiyat = fiyat_el.inner_text() if fiyat_el.is_visible() else "Fiyat okunamadı"
                mesaj = f"Stok Geldi!\nNaturalitter Bio Plant Cat Litter Tofu Kokusuz Pelet Kedi Kumu 6 x 2,5 Kg\nFiyat: {fiyat}\n{URL}"
                telegram_bildirim_gonder(mesaj)
                print("Ürün stokta, bildirim gönderildi.")
            else:
                print("Ürün şu an stokta yok (veya bot doğrulamasına takıldı).")
        except Exception as e:
            print(f"Hata oluştu: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    stok_kontrol()
