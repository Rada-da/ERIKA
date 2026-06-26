print(f"Domanda 1: Quale la capitale dell'Italia? ")
print(f"a)Torino" "   " "b)Milano" "  " "c)Roma")

risposta_uno = input("Inserisci risposta: ")

print(f"Domanda 2: Quanti transistor ha un processore moderno?")
print(f"a)Una decina" "   " "b)Milioni" "   " "c)Miliardi")

risposta_due = input("Inserisci riposta: ")

#CONTA PUNTEGGIO
punteggio = 0

#VERIFICA RISPOSTA
if risposta_uno == "c":
    punteggio = punteggio + 1

if risposta_due == "c":
    punteggio = punteggio + 1

#STAMPA PUNTEGGIO
print(f"Punteggio" ,punteggio, "/ 2")


