def bob() -> str:
    borne_bas = 1
    borne_haut = int(input("Quelle est la borne maximal ? "))

    nb_questions = 0
    milieu = (borne_bas + borne_haut) // 2

    reponse = input(f"Est-ce que c'est {milieu} ? ")

    while reponse != "égal" :

        nb_questions += 1

        if reponse == "inferieur" :
            borne_haut = milieu - 1
            if borne_bas > borne_haut : 
                print("c'est impossile tu ments ")
                break
        elif reponse == "superieur" :
            borne_bas = milieu + 1
            if borne_bas > borne_haut : 
                print("c'est impossile tu ments ")
                break
        
        milieu = (borne_bas + borne_haut) // 2
        reponse = input(f"Est-ce que c'est {milieu} ? ")

    nb_questions += 1
    print(f"Tu l'as trouvé au bout de {nb_questions} questions !")


bob()