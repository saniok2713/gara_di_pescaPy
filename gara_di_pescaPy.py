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
        case _:
            print("Non valido!")
