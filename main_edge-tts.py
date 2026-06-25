import os
import asyncio
import edge_tts
import pygame
import tempfile
import speech_recognition as sr
from openai import OpenAI

# ═══════════════════════════════════════════════════════
# CONFIGURAZIONE
# ═══════════════════════════════════════════════════════

client = OpenAI(
    base_url="https://models.github.ai/inference",
    api_key=os.getenv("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")  # 🔒 Usa variabile d'ambiente!
)

VOICE = "it-IT-ElsaNeural"
RATE = "-25%"      # Più lenta = più dolce
VOLUME = "+10%"

# ═══════════════════════════════════════════════════════
# TTS — VOCE REALISTICA
# ═══════════════════════════════════════════════════════

async def _parla_async(testo):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        tmp_path = tmp.name
    
    communicate = edge_tts.Communicate(testo, VOICE, rate=RATE, volume=VOLUME)
    await communicate.save(tmp_path)
    
    pygame.mixer.init()
    pygame.mixer.music.load(tmp_path)
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove(tmp_path)

def parla(testo):
    """Funzione sincrona — drop-in replacement della tua attuale"""
    asyncio.run(_parla_async(testo))

# ═══════════════════════════════════════════════════════
# STT — ASCOLTA (tuo codice, invariato)
# ═══════════════════════════════════════════════════════

def ascolta():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Sto ascoltando... parla pure!")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
        try:
            testo = recognizer.recognize_google(audio, language="it-IT")
            print(f"👤 Tu: {testo}")
            return testo
        except sr.UnknownValueError:
            print("❌ Non ho capito, puoi ripetere?")
            return None
        except sr.RequestError as e:
            print(f"❌ Errore di connessione: {e}")
            return None

# ═══════════════════════════════════════════════════════
# GPT — CHIEDI (tuo codice, invariato)
# ═══════════════════════════════════════════════════════

def chiedi_a_gpt(domanda):
    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "Sei un'AI Waifu dolce e affettuosa. Rispondi in italiano, brevemente, con tono caldo."},
                {"role": "user", "content": domanda}
            ],
            max_tokens=150,
            temperature=0.8
        )
        risposta = response.choices[0].message.content
        print(f"🤖 Waifu: {risposta}")
        return risposta
    except Exception as e:
        print(f"❌ Errore API: {e}")
        return "Mi dispiace, ho avuto un problema..."

# ═══════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════

def main():
    print("=" * 50)
    print("  🤖 AI WAIFU — VOCE REALISTICA")
    print("  Comandi: 'esci' per terminare")
    print("=" * 50)
    
    while True:
        domanda = ascolta()
        if domanda is None:
            continue
        if domanda.lower() in ["esci", "exit", "chiudi", "stop"]:
            parla("Arrivederci! Ti aspetto~ ♡")
            break
        
        risposta = chiedi_a_gpt(domanda)
        parla(risposta)
        print("-" * 50)

if __name__ == "__main__":
    main()