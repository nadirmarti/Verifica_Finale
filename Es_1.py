#Traccia 1
# Realizza una calcolatrice semplice con le cinque operazioni aritmetiche fondamentali, che esegua automaticamente una serie di
# calcoli preimpostati.

# REQUISITI FUNZIONALI
# Crea una Calcolatrice che gestisca al suo interno lo storico dei risultati e i metodi per somma, differenza, moltiplicazione,
# divisione e resto.
# Gestisci il caso di divisione per zero senza far bloccare il programma.
# Gestisci i casi di errore (es. input o valori non validi) evitando il crash dell'esecuzione.
# Prepara nel codice una serie di calcoli preimpostati sull'oggetto calcolatrice che utilizzino tutte le operazioni richieste.
# A ogni esecuzione di un metodo, registra un valore e stampa al termine l'elenco completo dei risultati ottenuti.



class Calcolatrice:

    def __init__(self): #definisce il costruttore della classe Calcolatrice
        self.risultati = [] #definisco la lista dei risultati come attributo della classe

    def somma(self, a, b): #funzione che prende due parametri a e b e restituisce la loro somma
        try:
            risultato = a + b
            self.risultati.append(risultato)
            return risultato
        except:
            print("Errore: valori non validi")
            self.risultati.append(None)
            return None

    def differenza(self, a, b): #funzione che prende due parametri a e b e restituisce la loro differenza
        try:
            risultato = a - b
            self.risultati.append(risultato)
            return risultato
        except:
            print("Errore: valori non validi")
            self.risultati.append(None)
            return None

    def moltiplicazione(self, a, b): #funzione che prende due parametri a e b e restituisce la loro moltiplicazione

        try: #uso il try per gestire eventuali errori di input o valori non validi
            risultato = a * b
            self.risultati.append(risultato)
            return risultato
        except: #gestisce il caso di errori di input o valori non validi come per esempio stringhe o None
            print("Errore: valori non validi")
            self.risultati.append(None)
            return None

    def divisione(self, a, b): #funzione che prende due parametri a e b e restituisce la loro divisione
        if b == 0: #gestisce il caso di divisione per zero senza far bloccare il programma
            print("Errore: divisione per zero")
            self.risultati.append(None)
            return None

        try:
            risultato = a / b
            self.risultati.append(risultato)
            return risultato
        except:
            print("Errore: valori non validi")
            self.risultati.append(None)
            return None

    def resto(self, a, b): #funzione che prende due parametri a e b e restituisce il loro resto
        if b == 0: #controllo se il divisore è zero per evitare l'errore di divisione per zero
            print("Errore: divisione per zero")
            self.risultati.append(None)
            return None

        try:
            risultato = a % b
            self.risultati.append(risultato)
            return risultato
        except:
            print("Errore: valori non validi")
            self.risultati.append(None)
            return None


# CREAZIONE CALCOLATRICE

calc = Calcolatrice()


# CALCOLI PREIMPOSTATI

print("Somma:", calc.somma(10, 5))

print("Differenza:", calc.differenza(10, 5))

print("Moltiplicazione:", calc.moltiplicazione(10, 5))

print("Divisione:", calc.divisione(10, 5))

print("Divisione per zero:", calc.divisione(10, 0))

print("Resto:", calc.resto(10, 3))

print("Somma con valori non validi:", calc.somma(10, "a"))


# PROVA DIVISIONE PER ZERO

print("\nProva errore:")
calc.divisione(10, 0)


# STAMPA STORICO

print("\nStorico dei risultati:")

for risultato in calc.risultati:
    print(risultato)