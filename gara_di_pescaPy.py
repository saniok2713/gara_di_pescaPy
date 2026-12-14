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
        self.partecipanti = []


codice_tesserato = 4
codice_gara = 1

tesserati = [
    Tesserato(1, "Alex", "Al", 15),
    Tesserato(2, "Robert", "Ro", 8),
    Tesserato(3, "Daniel", "Da", 31),
    Tesserato(4, "Mihai", "Mi", 24),
]

gare = [Gara(1, "Gara1", 15)]

gare[0].partecipanti = [
    {
        "tesserato": tesserati[0],
        "peso": 124.57,
        "numero": 5,
        "punteggio": 124.57 / 5,
    },
    {
        "tesserato": tesserati[1],
        "peso": 1865.8,
        "numero": 6,
        "punteggio": 1865.8 / 6,
    },
    {
        "tesserato": tesserati[2],
        "peso": 715.4,
        "numero": 3,
        "punteggio": 715.4 / 3,
    },
    {
        "tesserato": tesserati[3],
        "peso": 820.12,
        "numero": 4,
        "punteggio": 820.12 / 4,
    },
]


def nuovo_tesserato(codice):
    nome = input("Inserisci il nome: ")
    cognome = input("Inserisci cognome: ")
    data_n = input("Inserisci data nascita: ")
    tesserato = Tesserato(codice, nome, cognome, data_n)
    tesserati.append(tesserato)


def nuova_gara(codice):
    nome = input("Inserisci nome gara: ")
    data_g = input("Inserisci data gara: ")
    gara = Gara(codice, nome, data_g)
    gare.append(gara)


def cerca_tesserato(codice):
    for tesserato in tesserati:
        if tesserato.codice == codice:
            return tesserato
    return None


def cerca_gara(codice):
    for gara in gare:
        if gara.codice == codice:
            return gara
    return None


def controlla_tesserato(codice_t, codice_g):
    for gara in gare:
        if gara.codice == codice_g:
            for partecipante in gara.partecipanti:
                tesserato = partecipante["tesserato"]
                if tesserato.codice == codice_t:
                    return True
    return False


def cerca_tesserato_nelle_gare(codice_t):
    lista_gare = []
    for gara in gare:
        for partecipante in gara.partecipanti:
            tesserato = partecipante["tesserato"]
            if tesserato.codice == codice_t:
                lista_gare.append(gara)
    return lista_gare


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
            codice_tesserato += 1
            nuovo_tesserato(codice_tesserato)

        case 2:
            codice_gara += 1
            nuova_gara(codice_gara)

        case 3:
            codice_t = int(input("Inserisci codice tesserato: "))
            esito_tesserato = cerca_tesserato(codice_t)
            if esito_tesserato is None:
                print("Tesserato non trovato!")
            else:
                print(
                    f"Nome: {esito_tesserato.nome} Cognome: {esito_tesserato.cognome}"
                )
                codice_g = int(input("Inserisci codice gara: "))
                esito_gara = cerca_gara(codice_g)
                if esito_gara is None:
                    print("Gara non trovata!")
                else:
                    print(f"Nome: {esito_gara.nome} Data: {esito_gara.data}")
                    esito = controlla_tesserato(codice_t, codice_g)
                    if esito == True:
                        print("Gia inserito")
                    else:
                        esito = input("Vuoi assegnare tesserato all gara?(s/n) ")
                        if esito == "n":
                            print("Interrotto dal utente!")
                        else:
                            peso = float(input("Peso del pescato: "))
                            numero = int(input("Numero del pescato: "))
                            punteggio = peso / numero
                            partecipante = {
                                "tesserato": esito_tesserato,
                                "peso": peso,
                                "numero": numero,
                                "punteggio": punteggio,
                            }
                            esito_gara.partecipanti.append(partecipante)

        case 4:
            codice_t = int(input("Inserisci codice tesserato: "))
            esito_tesserato = cerca_tesserato(codice_t)
            if esito_tesserato is None:
                print("Tesserato non trovato!")
            else:
                print(
                    f"Nome: {esito_tesserato.nome} Cognome: {esito_tesserato.cognome} Data di nascita: {esito_tesserato.data_n}"
                )
                gare_trovate = cerca_tesserato_nelle_gare(codice_t)
                for gara in gare_trovate:
                    print(f"NomeGara: {gara.nome} Data: {gara.data}")
                    for partecipante in gara.partecipanti:
                        tesserato = partecipante["tesserato"]
                        if tesserato.codice == codice_t:
                            print(
                                f"Peso: {partecipante['peso']}  Numero pessci: {partecipante['numero']} Punteggio: {partecipante['punteggio']}"
                            )
        case 5:
            codice_g = int(input("Inserici il codice gara: "))
            esito_gara = cerca_gara(codice_g)
            if esito_gara is None:
                print("Gara non trovata!")
            else:
                print(f"Nome: {esito_gara.nome} Data: {esito_gara.data}")
                vincitore = max(esito_gara.partecipanti, key=lambda x: x["punteggio"])
                tesserato = vincitore["tesserato"]
                print("-------------------VINCITORE GARA-------------------")
                print(f"Nome: {tesserato.nome} Cognome: {tesserato.cognome}")
                print(
                    f"Peso: {vincitore['peso']} Numero pesci: {vincitore['numero']} Punteggio: {vincitore['punteggio']:.2f}"
                )
                print("----------------------------------------------------")
        case _:
            print("Non valido!")
