def Domanda(testo, opzioni, rispota):
    print({testo})
    print(opzioni)

    rispota_inserita = input("Risposta: ").lower().strip()

    if rispota_inserita == rispota:
        return 1
    else:
        return 0

#LISTA CON LE DOMANDE
domande = [
    {
        "testo": "Domanda 1: Quale la capitale dell'Italia?",
        "opzioni": "a)Torino.   b)Milano      c)Roma",
        "risposta": "c"
    },
    {
        "testo": "Domanda 2: Quanti transistor ha un processore moderno?",
        "opzioni": "a)Una decina    b)Milioni.      c)Miliardi ",
        "risposta": "c"
    }
]

#STAMPA E CALCOLO RIPOSTE
punteggio = 0
for domanda in domande:
    punto = Domanda(domanda["testo"], domanda["opzioni"], domanda["risposta"])
    punteggio += punto

print(f"Punteggio Totalizzato", punteggio , "/ 2")
    