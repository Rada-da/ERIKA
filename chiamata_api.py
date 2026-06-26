#=====================================
#1. Tu scivi il programma da tastiera 
#2. Il programma lo manda a OpenAI
#3. Stampa la riposta
#=====================================
import openai 
from openai import OpenAI


client = OpenAI(
    base_url="https://models.github.ai/inference",
    api_key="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"  # Incolla qui il tuo github_pat_...
)


def Chidi_a_gpt(domanda):
    risposta = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": domanda}
        ]
    )

    return risposta.choices[0].message.content   # ✅ Sintassi nuova

while True:
    testo = input("Tu: ")

    if testo == "esci":
        break

    risposta_gpt = Chidi_a_gpt(testo)
    print("GPT:", risposta_gpt)
