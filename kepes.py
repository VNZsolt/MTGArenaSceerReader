import os
import io
import base64
import requests
import keyboard  # pip install keyboard
from PIL import Image, ImageGrab
from dotenv import load_dotenv
import time

# 0. Környezeti változók betöltése
load_dotenv()
API_KEY = os.getenv("PERPLEXITY_API_KEY")

if not API_KEY:
    print("❌ Hiba: Nem található az API kulcs a .env fájlban!")
    exit()

def process_screen():
    print("\n📸 Screenshot készítése folyamatban...")
    
    try:
        # 1. Teljes képernyőkép készítése (automatikusan érzékeli a felbontást, pl. 4K)
        screenshot = ImageGrab.grab()
        
        # 2. Átméretezés FullHD-ra (1920x1080)
        # A LANCZOS szűrő biztosítja a legjobb minőséget kicsinyítésnél
        screenshot = screenshot.resize((1920, 1080), Image.Resampling.LANCZOS)
        
        # 3. Konvertálás Base64-be
        buffered = io.BytesIO()
        screenshot.save(buffered, format="JPEG", quality=85)
        base64_image = base64.b64encode(buffered.getvalue()).decode('utf-8')
        
        print("📡 Küldés a Perplexity API-nak...")

        # 4. API Hívás
        payload = {
            "model": "sonar-pro",
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "listázd ki a magic lapok neveit a képröl. Ne irj headereket mint (**Felső sor:**) , és minden név után legyen vesszö és utánna az adott kártya bal felsö kordinátája"},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                        }
                    ]
                }
            ],
            "max_tokens": 300
        }

        headers = {"Authorization": f"Bearer {API_KEY}"}
        response = requests.post("https://api.perplexity.ai/chat/completions", json=payload, headers=headers)

        if response.status_code == 200:
            content = response.json()['choices'][0]['message']['content']
            print("✅ Eredmény:")
            print("-" * 30)
            print(content)
            print("-" * 30)
        else:
            print(f"❌ API Hiba {response.status_code}:", response.text)
            
    except Exception as e:
        print(f"❌ Hiba történt a feldolgozás közben: {e}")

    print("👀 Várakozás a következő 'Ctrl+Shift+Space' lenyomásra... (Kilépés: Ctrl+C a terminálban)")

# Hotkey regisztrálása
# Fontos: A függvényt nem hívjuk meg (), csak átadjuk referenciaként
keyboard.add_hotkey('ctrl+shift+space', process_screen)

print("🚀 A program elindult a háttérben.")
print("Nyomd meg a [Ctrl + Shift + Space] kombinációt a képernyő elemzéséhez.")
print("A leállításhoz nyomj Ctrl+C-t itt a terminálban.")

# Végtelen ciklus, hogy a script ne lépjen ki
try:
    keyboard.wait()
except KeyboardInterrupt:
    print("\n👋 A program leállt.")
