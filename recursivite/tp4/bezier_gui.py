from typing import Optional
from bezier import *
from fltk import *

RAYON = 4
SEUIL = 1
LARGEUR_FENETRE = 800
HAUTEUR_FENETRE = 600
COUL_ANCRE = 'blue'
COUL_ANCRE_ACTIVE = 'red'

def coordonnees(ancre):
    """Renvoie les coordonnées de l'ancre reçue en paramètre."""
    return ancre[0]


def forme(ancre):
    """Renvoie l'identifiant du dessin de l'ancre reçue en paramètre."""
    return ancre[1]


def liste_coordonnees(ancres):
    """Renvoie la liste des coordonnées des ancres reçues en paramètre."""
    return [coordonnees(ancre) for ancre in ancres]


def place_ancre(clic, indice, ancres, active=False):
    """Place une nouvelle ancre ou l'ancre en cours de déplacement.

    Un nouvelle ancre est créée si indice vaut None, sinon l'ancre désignée
    par indice dans la liste ancres est placée aux coordonnées indiquées par
    clic.
    """
    x, y = clic
    couleur = COUL_ANCRE_ACTIVE if active else COUL_ANCRE
    nouv = cercle(x, y, RAYON, couleur)
    if indice is None:
        ancres.append((clic, nouv))
    else:
        efface(forme(ancres[indice]))
        ancres[indice] = (clic, nouv)
    trace_bezier(ancres)


def selectionne_ancre(clic, ancres):
    for i, p in enumerate(ancres):
        if distance(clic, coordonnees(p)) <= RAYON:
            efface(forme(p))
            return i
    return None


def supprime_ancre(indice, ancres):
    if indice is not None:
        objet = forme(ancres.pop(indice))
        efface(objet)
        trace_bezier(ancres)


def trace_ligne_brisee(points, couleur='black', etiquette='courbe'):
    """Trace la ligne brisée passant par tous les points de la liste."""
    for i in range(len(points) - 1):
        ax, ay = points[i]
        bx, by = points[i + 1]
        ligne(ax, ay, bx, by, couleur=couleur, tag=etiquette)


def trace_bezier(ancres):
    """ Trace la courbe de Bézier dont les ancres sont données.
    """
    if len(ancres) >= 2:
        efface('courbe')
        coords = liste_coordonnees(ancres)
        courbe = bezier_casteljau(coords, SEUIL)
        trace_ligne_brisee(courbe)


def dessine(ancres, selection):
    """Dessine la courbe de Bézier pour les ancres fournies."""
    efface('constr')
    if selection is not None:
        pos = abscisse_souris(), ordonnee_souris()
        place_ancre(pos, selection, ancres, active=True)
    mise_a_jour()


def traite_clic_gauche(ev, selection):
    """Traite un clic gauche, en fonction de la sélection courante.

    La sélection est l'indice d'une ancre, ou None. Si elle vaut None,
    une ancre est sélectionnée si le clic tombe sur une ancre, sinon une
    nouvelle ancre est créée. Si elle a une valeur entière, l'ancre à cet
    indice est placée à la position du clic.

    La nouvelle sélection est renvoyée.
    """
    clic = abscisse(ev), ordonnee(ev)
    if selection is None:
        indice = selectionne_ancre(clic, ancres_courantes)
        if indice is None:
            place_ancre(clic, indice, ancres_courantes)
        return indice
    else:
        place_ancre(clic, selection, ancres_courantes)
        return None


if __name__ == '__main__':
    ancres_courantes = []
    selection = None
    cree_fenetre(LARGEUR_FENETRE, HAUTEUR_FENETRE)
    while True:
        dessine(ancres_courantes, selection)
        ev = donne_ev()
        tev = type_ev(ev)
        if tev == 'ClicGauche':
            selection = traite_clic_gauche(ev, selection)
        elif tev == 'ClicDroit':
            supprime_ancre(selection, ancres_courantes)
            selection = None
        elif tev == 'Quitte':
            break

    ferme_fenetre()
