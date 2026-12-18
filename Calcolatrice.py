#Esercizio due classe

class Calcolatrice:

    def __init__(self): #definisce il costruttore della classe Calcolatrice
        self.risultati = []

    def somma(self, a, b): #funzione che prende due parametri a e b e restituisce la loro somma
        risultato = a + b
        self.risultati.append(risultato)
        return risultato

    def differenza(self, a, b): #funzione che prende due parametri a e b e restituisce la loro differenza
        risultato = a - b
        self.risultati.append(risultato)
        return risultato

    def moltiplicazione(self, a, b): #funzione che prende due parametri a e b e restituisce la loro moltiplicazione
        risultato = a * b
        self.risultati.append(risultato)
        return risultato

    def divisione(self, a, b): #funzione che prende due parametri a e b e restituisce la loro divisione
        if b == 0:
            print("Errore: divisione per zero!")
            self.risultati.append(None)
            return None

        risultato = a / b
        self.risultati.append(risultato)
        return risultato

    def resto(self, a, b): #funzione che prende due parametri a e b e restituisce il loro resto
        if b == 0:
            print("Errore: divisione per zero!")
            self.risultati.append(None)
            return None

        risultato = a % b
        self.risultati.append(risultato)
        return risultato
