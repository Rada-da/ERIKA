risposta = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Ciao"}]
)

print("Tipo:", type(risposta))
print("\n--- Attributi disponibili ---")
print([x for x in dir(risposta) if not x.startswith("_")])  # Solo attributi pubblici
print("\n--- Contenuto di 'choices' ---")
print(risposta.choices)
print("\n--- Primo elemento di choices ---")
print(risposta.choices[0])
print("\n--- Tipo del primo elemento ---")
print(type(risposta.choices[0]))