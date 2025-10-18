meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "CHILL":"una expresion que se usa para reflejar tranquilidad",
            "PIOLA":"expresion de algo bueno",
            "ROFL" : "una respuesta a una broma",
            "CREEPY" : "aterrador, siniestro",
            }
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print("si se a encontrado la palabra",meme_dict)
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print(" NO SE A ENCONTRADO LA PALABRA") 


 


