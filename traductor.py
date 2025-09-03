meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD" : "reaccionar a algún chiste",
            "X2" : "cuando a alguien le pasa algo que a otra persona",
            "CREEPY" : "aterrador, siniestro",
            "AGGRO" : "ponerse enojado"
            }

while True:
    word = input("Escribe una palabra que no entiendas : ").upper()
    if word == "SALIR":
        print("saliendo...")
        break
    if word in meme_dict.keys():
        print("Significado : ", meme_dict[word])
    else:
        print("Lo sentimos, la palabra no está")
