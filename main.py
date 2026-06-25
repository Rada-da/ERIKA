import os
import speech_recognition as sr
import pyttsx3
from openai import OpenAI

# ═══════════════════════════════════════════════════════
# CONFIGURAZIONE E INIZIALIZZAZIONE GITHUB MODELS
# ═══════════════════════════════════════════════════════

# Inizializza il client OpenAI puntando ai server di GitHub Models
client = OpenAI(
    base_url="https://models.github.ai/inference",
    api_key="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"  # Incolla qui il tuo github_pat_...
)

# Inizializza il motore di sintesi vocale (TTS)
engine = pyttsx3.init()
engine.setProperty('rate', 180)      # velocità parole/minuto
engine.setProperty('volume', 0.9)    # volume 0.0 - 1.0

# Configurazione opzionale della voce italiana
voices = engine.getProperty('voices')
for i, voice in enumerate(voices):
    if "it" in voice.languages or "italian" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break

# ═══════════════════════════════════════════════════════
# FUNZIONE 1: ASCOLTA L'UTENTE (Speech-to-Text)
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
# FUNZIONE 2: INVIA A GITHUB MODELS (GPT-4o)
# ═══════════════════════════════════════════════════════
def chiedi_a_gpt(domanda):
    try:
        # Struttura aggiornata per la nuova libreria OpenAI (v1.0+)
        response = client.chat.completions.create(
            model="gpt-4o",  # Usiamo GPT-4o gratis tramite GitHub
            messages=[
                {"role": "system", "content": "Sei un assistente utile e conciso. Rispondi in italiano in modo breve, ideale per essere letto a voce."},
                {"role": "user", "content": domanda}
            ],
            max_tokens=250,         # Risposte più corte sono migliori per la sintesi vocale
            temperature=0.7
        )
        
        # Estrazione corretta del testo della risposta
        risposta = response.choices[0].message.content
        print(f"🤖 GPT-4o: {risposta}")
        return risposta
        
    except Exception as e:
        print(f"❌ Errore API GitHub/OpenAI: {e}")
        return "Mi dispiace, ho avuto un problema a contattare il server."

# ═══════════════════════════════════════════════════════
# FUNZIONE 3: PARLA LA RISPOSTA (Text-to-Speech)
# ═══════════════════════════════════════════════════════
def parla(testo):
    engine.say(testo)
    engine.runAndWait()

# ═══════════════════════════════════════════════════════
# PROGRAMMA PRINCIPALE
# ═══════════════════════════════════════════════════════
def main():
    print("=" * 50)
    print("  ASSISTENTE VOCALE CON GPT-4o (GITHUB MODELS)")
    print("  Comandi: 'esci' per terminare")
    print("=" * 50)
    
    while True:
        domanda = ascolta()
        
        if domanda is None:
            continue
        
        if domanda.lower() in ["esci", "exit", "chiudi", "stop"]:
            parla("Arrivederci!")
            break
        
        risposta = chiedi_a_gpt(domanda)
        parla(risposta)
        print("-" * 50)

if __name__ == "__main__":
    main()