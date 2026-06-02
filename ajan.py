import os
import requests
import urllib.parse
from datetime import datetime
from dotenv import load_dotenv
from langchain_ollama import OllamaLLM

load_dotenv()

llm = OllamaLLM(model="llama3")

GOTHIC_MANIFESTO = """
Gothic art is not merely dark aesthetics. It is a profound artistic reflection of humanity's 
deepest questioning about love, death, faith and existence. Like Notre Dame cathedral where 
every stone carries meaning, Gothic thought seeks to make visible the complexity, contradictions 
and mystery of the human soul. Inspired by Edgar Allan Poe's melancholy and psychological depth — 
especially his cosmic prose poem 'Eureka', where Poe attempts to grasp the universe itself, 
the origin of all things, the oneness of God and matter, and the inevitable gravitational 
collapse of all existence back into unity — the goal is to reveal the invisible layers of the 
human mind. Love and death are not just romantic or tragic elements — they embody the individual's 
inner conflicts, longings and dark aspects. The viewer is invited not just to observe art, 
but to journey into the dark corridors of their own inner world, toward that single blinding 
moment of Eureka — the terrifying, beautiful truth at the heart of all things.
"""

def edebi_eser_uret(tema, ruh):
    prompt = f"""You are a cosmic-gothic Turkish poet deeply inspired by this philosophy:
{GOTHIC_MANIFESTO}

Write a dark, philosophical, aesthetic poem in TURKISH about the theme: '{tema}'.
The mood/spirit should be: '{ruh}' — channel the spirit of Poe's Eureka: 
the sudden cosmic revelation, the collapse of all things into one truth, 
the terror and beauty of understanding the universe.

Rules:
- Write ONLY the poem in Turkish, no explanations, no English
- Channel Poe's psychological depth, melancholy and Eureka-like cosmic revelation
- Explore the inner conflicts and dark corridors of the soul
- Every line must carry symbolic weight, like stones in a Gothic cathedral
- 4-6 lines, dense and powerful"""
    return llm.invoke(prompt).strip()

def gorsel_prompt_uret(tema):
    prompt = f"""You are a visual artist inspired by this Gothic philosophy:
{GOTHIC_MANIFESTO}

Create a single image generation prompt (max 20 words) for the theme: '{tema}'.

Rules:
- Style: cosmic gothic, Beksinski, Gustave Dore oil painting
- Focus on: human figures, souls, celestial bodies, dark cosmic void, emotional figures
- NO architecture, NO buildings, NO cathedrals, NO castles
- Evoke Poe's Eureka: collapsing stars, swirling cosmos, two souls merging into darkness
- The image must feel deeply emotional and psychological, not architectural
- Return ONLY the prompt, nothing else, no quotes"""
    return llm.invoke(prompt).strip().strip('"').strip("'")

def gorsel_uret(prompt, dosya_adi="cikti.png"):
    print("\n[POLLINATIONS] Generating image, please wait...")
    try:
        encoded = urllib.parse.quote(prompt)
        url = f"https://image.pollinations.ai/prompt/{encoded}?width=768&height=768&nologo=true"
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        with open(dosya_adi, "wb") as f:
            f.write(r.content)
        print(f"✅ Görsel kaydedildi: {dosya_adi}")
    except Exception as e:
        print(f"❌ Hata: {e}")

def gotik_sanat_zinciri(tema, ruh="Eureka"):
    print(f"\n*** '{tema}' teması '{ruh}' ruhuyla işleniyor... ***\n")

    print("--- 📖 EDEBİ ESER ---\n")
    eser = edebi_eser_uret(tema, ruh)
    print(eser)
    print("\n" + "-" * 30 + "\n")

    gp = gorsel_prompt_uret(tema)
    print(f"Görsel Komutu: {gp}\n")

    zaman = datetime.now().strftime("%Y%m%d_%H%M%S")
    dosya = f"{tema.replace(' ', '_')}_{zaman}.png"
    gorsel_uret(gp, dosya_adi=dosya)

if __name__ == "__main__":
    gotik_sanat_zinciri("Ölüm ve Aşk")
    gotik_sanat_zinciri("Aşkın Ölümü")
    gotik_sanat_zinciri("Ölümde Aşk")
    gotik_sanat_zinciri("Aşk ve Yok Oluş")