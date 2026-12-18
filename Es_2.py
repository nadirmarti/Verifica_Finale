#Traccia 2

# Estendi la calcolatrice della Traccia 1 rendendola interattiva e separandola dal file principale: il programma deve continuare a
# chiedere quale operazione eseguire finché non viene richiesto di uscire.
# REQUISITI FUNZIONALI
# La Calcolatrice (con le cinque operazioni e lo storico dei risultati) non deve essere scritta nello stesso file del programma
# principale, ma salvata in un file separato e importata.
# Esegui il programma in modo che continui a chiedere continuamente in input quale operazione eseguire e i relativi numeri.
# Richiama il metodo corrispondente sull'oggetto importato, restituisci il risultato all'utente e registra il risultato.
# Il programma termina inserendo exit ; prima della chiusura, stampa tutto lo storico.

from Calcolatrice import Calcolatrice

print("Benvenuto nella calcolatrice interattiva!")
calc = Calcolatrice()

while True:
    operazione = input("Inserisci l'operazione da eseguire (somma, differenza, moltiplicazione, divisione, resto) o 'exit' per uscire: ")

    if operazione == "exit":
        break

# richiesta dei due numeri da parte dell'utente
    a = input("Inserisci il primo numero: ")
    b = input("Inserisci il secondo numero: ")

    try: #converto i valori inseriti in float per poter eseguire le operazioni matematiche
        a = float(a)
        b = float(b)
    except ValueError: #gestisce il caso in cui l'utente inserisca valori non numerici
        print("Errore: valori non validi")
        continue

    #annidamento if else per richiamare il metodo corrispondente all'operazione richiesta dall'utente

    if operazione == "somma":
        risultato = calc.somma(a, b)
    elif operazione == "differenza":
        risultato = calc.differenza(a, b)
    elif operazione == "moltiplicazione":
        risultato = calc.moltiplicazione(a, b)
    elif operazione == "divisione":
        risultato = calc.divisione(a, b)
    elif operazione == "resto":
        risultato = calc.resto(a, b)
    else:
        print("Operazione non valida")
        continue

 #controllo se il risultato è None per evitare di stampare valori non validi
    if risultato is not None:
        print(f"Risultato: {risultato}")

# Stampa lo storico dei risultati
print("\nStorico dei risultati:")
for risultato in calc.risultati:
    print(risultato)