"""Implémentation de l'algorithme de Casteljau pour la construction d'une
courbe de Bézier.

Dans toute la suite, les points seront représentés par des couples de nombres
flottants.
"""
from pprint import pprint


def distance(point1, point2):
    """Renvoie la distance euclidienne de point1 à point2.

    >>> distance((1, 2), (4, 6))
    5.0
    """
    x1, y1 = point1
    x2, y2 = point2
    dx = x1 - x2
    dy = y1 - y2
    return (dx * dx + dy * dy) ** .5


def distance_max(points):
    """Renvoie la distance maximale entre deux points successifs de la liste
    points.

    >>> distance_max([(0, 0), (1, 0), (1, 1), (0, 1)])
    1.0
    """

    max_dis = 0
    for i in range (len(points) - 1):
        dis = distance(points[i], points[i + 1])
        if dis > max_dis:
            max_dis = dis
    return max_dis


def milieu(point1, point2):
    """Renvoie le point situé au milieu du segment formé par point1 et point2.

    >>> milieu((0.5, 0), (1, 0.5))
    (0.75, 0.25)
    """
    x1, y1 = point1
    x2, y2 = point2
    return ((x1 + x2) / 2, (y1 + y2) / 2)


def milieux(points):
    """Renvoie la liste des milieux des couples de points successifs dans la
    liste points.

    >>> milieux([(0, 0), (1, 0), (1, 1), (0, 1)])
    [(0.5, 0.0), (1.0, 0.5), (0.5, 1.0)]
    """
    mi = []
    for i in range(len(points) - 1):
        mi.append(milieu(points[i], points[i+1]))
    return mi




def etape_casteljau(points):
    """Renvoie le résultat d'une étape de Casteljau appliquée à la liste
    points, sous la forme de deux listes de points.

    Consulter l'énoncé pour le détail de ce calcul. Attention, la fonction
    doit renvoyer *deux* listes de points, de même taille que la liste `points`.

    >>> pprint(etape_casteljau([(0, 0), (1, 0), (1, 1), (0, 1)]))
    ([(0, 0), (0.5, 0.0), (0.75, 0.25), (0.75, 0.5)],
     [(0.75, 0.5), (0.75, 0.75), (0.5, 1.0), (0, 1)])
    """
    lst = [points]
    
    while len(lst[-1]) > 1:
        nouvelle_ligne = milieux(lst[-1])  
        lst.append(nouvelle_ligne)
    
    lst_rouge = [ligne[0] for ligne in lst]
    lst_bleu  = [ligne[-1] for ligne in lst][::-1]
    
    return lst_rouge, lst_bleu
    
    
    
#print(etape_casteljau([(0,0), (1,0), (1,1), (0,1)]))

def bezier_casteljau(points, seuil: float):
    """Renvoie la courbe de Bézier dont les points de contrôle sont donnés
    par la liste points.

    Le résultat est donné sous la forme d'une liste dont deux points
    successifs quelconques sont à distance inférieure à seuil.

    Cette fonction doit être récursive. Consulter l'énoncé pour les détails
    de l'algorithme.

    >>> bezier_casteljau([(0, 0), (1, 0), (1, 1), (0, 1)], 1)
    [(0, 0), (1, 0), (1, 1), (0, 1)]
    >>> pprint(bezier_casteljau([(0, 0), (1, 0), (1, 1), (0, 1)], 0.5))
    [(0, 0),
     (0.5, 0.0),
     (0.75, 0.25),
     (0.75, 0.5),
     (0.75, 0.75),
     (0.5, 1.0),
     (0, 1)]
    >>> pprint(bezier_casteljau([(0, 0), (1, 0), (1, 1), (0, 1)], 0.25))
    [(0, 0),
     (0.25, 0.0),
     (0.4375, 0.0625),
     (0.5625, 0.15625),
     (0.6875, 0.25),
     (0.75, 0.375),
     (0.75, 0.5),
     (0.75, 0.625),
     (0.6875, 0.75),
     (0.5625, 0.84375),
     (0.4375, 0.9375),
     (0.25, 1.0),
     (0, 1)]
    """
    if distance_max(points) <= seuil:
        return points
    else:
        lst_rouge, lst_bleu = etape_casteljau(points)
        return bezier_casteljau(lst_rouge, seuil) + bezier_casteljau(lst_bleu, seuil)[1:]


if __name__ == "__main__":
    from doctest import testmod
    testmod()
