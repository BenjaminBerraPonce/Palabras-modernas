meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "ROFL": "una respuesta a una broma",
            "CREEPY": "aterrador, siniestro",
            "SHEESH": "ligera desaprobacion",
            "AGGRO": "ponerse agresivo/enojado"
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    print(word, "significa" ,meme_dict[word])
else:
    print("No tengo info de esa palabra")
