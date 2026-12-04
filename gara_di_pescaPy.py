class Tesserato:
    def __init__(self, codice, nome, cognome, data_n):
        self.codice = codice
        self.nome = nome
        self.cognome = cognome
        self.data_n = data_n


class Gara:
    def __init__(self, codice, nome, data):
        self.codice = codice
        self.nome = nome
        self.data = data
        self.tesserati = []


def nuovo_tesserato(codice):
    nome = input("Inserisci il nome: ")
    cognome = input("Inserisci cognome: ")
    data_n = input("Inserisci data nascita: ")
    tesserato = Tesserato(codice, nome, cognome, data_n)
    tesserati.append(tesserato)


codice_tesserato = 0
tesserati = []
gare = []

run = True
while run:
    print("----GARA DI PESCA----")
    print("1: Nuovo tesserato")
    print("2: Nuova gara")
    print("3: Registra risultato")
    print("4: Scheda tesserato")
    print("5: Vincitore gara")
    print("0: ESCI")
    scelta = int(input("Scelta: "))
    match scelta:
        case 0:
            run = False
            print("A PRESTO!")
        case 1:
            nuovo_tesserato(codice_tesserato)

        case 2:
            pass

        case 3:
            pass

        case 4:
            pass

        case 5:
            pass

        case _:
            print("Non valido!")
