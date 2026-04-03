from string import punctuation
# Exo 1

def saisi() -> dict :
    """
    Fonction qui demande les informations d'un étudiant et les retourne sous forme de dictionnaire.
    """
    numero = int(input("Numéro : "))    # on demande à l'utilisateur le numero étudiant
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    date_naissance = input("Date de naissance : ")
    note = float(input("Note AP1 : "))
    
    d = {   #dictionnaire qui contient les info des etudiants
        "numero": numero,
        "nom": nom,
        "prenom": prenom,
        "date_naissance": date_naissance,
        "note": note
    }
    
    return d

def saisi_multiple() -> list :
    """
    Fonction qui demande les informations de plusieurs étudiants et les retourne sous forme de liste de dictionnaires.
    """
    lst_etudiants = []
    nb_etudiant = int(input("Nombre d'étudiants ? "))

    for i in range(nb_etudiant):
        info_etudiant = saisi()
        lst_etudiants.append(info_etudiant)
    
    return lst_etudiants


def saisi_complet(liste_etudiants):
    """
    Fonction qui affiche les informations de plusieurs étudiants à partir d'une liste de dictionnaires.
    """
    for etudiant in liste_etudiants:
        print(f"{etudiant["numero"]} : {etudiant["nom"]} {etudiant["prenom"]} {etudiant["date_naissance"]} - Note : {etudiant["note"]}")
        print(etudiant["numero"], ": ", etudiant["nom"] , etudiant["prenom"] , etudiant["date_naissance"] , "- Note : ", etudiant["note"] )

    

# Exo 2

def ajoute_occurrence(dico, mot):
    """*
    Fonction qui ajoute une occurrence d'un mot dans un dictionnaire de comptage.
    """
    if mot in dico : 
        dico[mot] += 1
    else : 
        dico[mot] = 1
    return dico

def supprime_ponctuation(chaine):
    """
    Fonction qui remplace la ponctuation dans une chaîne de caractères par des espaces.
    """
    nouvelle_chaine = ""
    for signe in chaine:
        if signe in punctuation:
            nouvelle_chaine += " "
        else:
            nouvelle_chaine += signe
    return nouvelle_chaine

def compte_mots(chaine):
    """
    fonction qui compte le nombre d'occurence de chaque mot dans une chaine de carctères.
    """
    dico = {}
    chaine_netoye = supprime_ponctuation(chaine)
    liste_mots =  chaine_netoye.split()
    for mot in liste_mots:
        ajoute_occurrence(dico, mot)
    return dico 

def compte_mots_total(dico):
    """fonction qui compte le nombre total d'occurance d'un dictionnaire."""
    total = 0
    for valeur in dico.values():
        total += valeur
    return total

def question5():
    nom_fichier = input("Quel est le nom du ficbier que vous sohaitez utiliser ? : ")
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        contenu = fichier.read()
    dico_occurence = compte_mots(contenu)
    total = compte_mots_total(dico_occurence)
    print(f"Nombre total : {total}, les occurence {dico_occurence}")
    for mot, occurence in dico_occurence.items():
        print(f"{mot} : {occurence}")

def question6():
    """Programme qui utilise les arguments de la ligne de commande"""
    from sys import argv
    
    if len(argv) < 2:
        print("Usage : python3 monProgramme.py nom_fichier.txt")
        return
    
    nom_fichier = argv[1]
    
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        contenu = fichier.read()
    
    dico_occurrences = compte_mots(contenu)
    total = compte_mots_total(dico_occurrences)
    
    print(f"Nombre total de mots : {total}")
    print("\nOccurrences de chaque mot :")
    for mot, occurrence in dico_occurrences.items():
        print(f"{mot} : {occurrence}")

def affiche_mots(nom_fichier):
    """Affiche les statistiques complètes d'un fichier"""
    with open(nom_fichier, "r", encoding="utf-8") as fichier:
        contenu = fichier.read()
    
    dico_occurrences = compte_mots(contenu)
    total = compte_mots_total(dico_occurrences)
    nb_mots_differents = len(dico_occurrences)
    
    print(f"nombre de mots: {total} - nombre de mots différents: {nb_mots_differents}")
    
    for mot, occurrence in dico_occurrences.items():
        print(f"{mot} : {occurrence}")


#Exo 3

 

if __name__ == "__main__":
    #exo 1
    #essaie = saisi_multiple()
    #print(essaie)
    #saisi_complet(essaie)
    
    #exo 2
    un_dico = {'tata': 8, 'tutu': 42, 'titi': 2, 'toto': 3}
    #print(ajoute_occurrence(un_dico,'tito'))
    chaine = "le chat et le chien!!!!!!"
    #print(supprime_ponctuation(chaine))
    #print(compte_mots(chaine))
    un_dico={'tata': 8, 'tutu': 42, 'tati': 1, 'titi': 3, 'toto': 3}
    #print(compte_mots_total(un_dico))
    #programme()
    question6()

