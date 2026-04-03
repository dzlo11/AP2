import random

def alice() -> str: 

    limite = int(input("Quelle est la borne maximal ? "))
    nb_secret = random.randint(1, limite)
    
    print(f"Alice : Je pense à un nombre compris entre 1 et {limite}")
    nb_questions = 0
    
    reponse_bob = int(input("Bob : Le nombre auquel tu penses est-il égal à : "))

    while reponse_bob != nb_secret :

        nb_questions += 1 

        if nb_secret < reponse_bob : 
            print("non, il est plus petit")
        elif nb_secret > reponse_bob :
            print("non, il est plus grand")

        reponse_bob = int(input("Bob : Est-il égale à : ")) 
        
    nb_questions += 1
    print(f"oui, tu l'as trouve au bout de {nb_questions} questions !")



# tu dois expliquer si la strategie a adopter pour obtenir la reponse et en combien de questions tu pourrais gagner un estimation pour savoir si on realise plusier parties on pourrait le trouver en x coup mais ceci varie de la limite. Si la limite est grande on aura besoinde bcp plus de question mais on pourra utilise un recheche dicothomique pour racoursir l'intervalle de recherche 

def alice_fourbe() -> str:
    
    borne_haut = int(input("Quelle est la borne maximal ? "))
    borne_bas = 1

    nb_questions = 0

    while True :

        reponse_bob = int(input("Bob : Le nombre auquel tu penses est-il égal à : "))

        partie_gauche = reponse_bob - borne_bas
        partie_droite = borne_haut - reponse_bob 

        nb_questions += 1 

        if borne_bas == borne_haut and borne_bas == reponse_bob : 
            print("oui")
            break
        elif partie_gauche >= partie_droite :
            print("plus petit")
            borne_haut = reponse_bob - 1
        else : 
            print("plus grand")
            borne_bas = reponse_bob + 1
    
    print(f"Gagné en {nb_questions} coups !")


alice_fourbe()
