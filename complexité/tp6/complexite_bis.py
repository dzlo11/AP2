## Exercice 1 - Tracé de courbes

import math

from matplotlib import pyplot as plt

def trace_courbes(abscisses, series,
                  title='', xlabel='', ylabel=''):
    """
    - `abscisses` : une liste de nombres représentant l'intervalle sur lequel
                  on veut tracer les courbes
    - `series` un dictionnaire dont chaque entrée est le nom d'une fonction,
    et la valeur `ordonnees` associée est une liste de nombres représentant
    les valeurs de la fonction sur l'intervalle `abscisses`.

    Pour chaque entrée `nom` du dictionnaire series, trace la courbe
    des ordonnees avec la legende nom dans matplotlib sur l'intervalle
    donné par la liste abscisses.
    Les paramètres optionnels title, xlabel et ylabel donnent le titre du
    graphique et les étiquettes des axes x et y.
    """
    for nom, donnees in series.items():
        plt.plot(abscisses, donnees, label=nom)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.show()


n_valeurs = list(range(1, 101))
y1 = [math.log(n+1, 2) for n in n_valeurs]
y2 = [math.log(n, 2)+1 for n in n_valeurs]
y3 = [len(bin(n)[2:]) for n in n_valeurs]

dico = {
    "log(n+1, 2)" : y1,
    "log(n, 2) + 1" : y2,
    "bin(n)" : y3
}

trace_courbes(n_valeurs, dico)

## Exercice 2 - Chronométrage de fonction

from timeit import timeit


def chrono(fonction, args, nombre=100000):
    """
    - `fonction` : le nom d'une fonction
    - `args` : la liste de ses arguments
    Renvoie le temps d'exécution en secondes de `nombre` répétitions de
    l'appel fonction(*args), c'est-à-dire l'appel à `fonction` sur
    les arguments listés dans `args`.
    """

    # le plus simple est de passer à la fonction timeit une fonction sans
    # argument, donc on doit définir une fonction auxiliaire
    def f():
        # passe un par un chaque argument de la liste args à
        # la fonction
        return fonction(*args)

    return timeit(f, number=nombre)


def croissant(n):
    """Renvoie la liste des nombres entiers de 0 à n-1 par ordre croissant."""
    res = []
    for i in range(n):
        res.append(i)
    return res


def decroissant(n):
    """Renvoie la liste des nombres entiers de 0 à n-1 par ordre décroissant."""
    res = []
    for i in range(n):
        res.insert(0, i)
    return res


print(chrono(croissant, [500]))
print(chrono(decroissant, [500]))

## Exercice 3 - Calculs de puissance

def puissance_native(a, n):
    return a ** n


def puissance1_rec(a, n):
    if n == 0:
        return 1
    else:
        return a * puissance1_rec(a, n-1)


def puissance1_iter(a, n):
    res = 1
    for _ in range(n):
        res *= a
    return res


def puissance2_rec(a, n):
    if n == 0:
        return 1
    else:
        tmp = puissance2_rec(a * a, n // 2)
        if n % 2 == 1:
            tmp *= a
        return tmp


def puissance2_iter(a, n):
    res = 1
    while n > 0:
        if n % 2 == 1:
            res *= a
        a *= a
        n //= 2
    return res


def puissance3_rec(a, n):
    if n == 0:
        return 1
    else:
        tmp = puissance3_rec(a, n // 2)
        tmp *= tmp
        if n % 2 == 1:
            tmp *= a
        return tmp


def puissance3_iter(a, n):
    res = 1
    for d in bin(n)[2:]:
        res *= res
        if d == '1':
            res *= a
    return res


## Exercice 4 - Renversement de liste

def renverse_1(lst):
    if len(lst) == 0:
        return []
    else:
        return renverse_1(lst[1:]) + [lst[0]]


def renverse_2(lst):
    if len(lst) == 0:
        return []
    else:
        res = renverse_2(lst[1:])
        res.append(lst[0])
        return res


def renverse_3(lst, i=0):
    if i == len(lst):
        return []
    else:
        res = renverse_3(lst, i+1)
        res.append(lst[i])
        return res


def renverse_4(lst):
    res = []
    for e in lst:
        res.insert(0, e)
    return res


def renverse_5(lst):
    res = []
    for e in lst[::-1]:
        res.append(e)
    return res


def renverse_6(lst):
    res = []
    for i in range(len(lst)-1, -1, -1):
        res.append(lst[i])
    return res


def renverse_7(lst):
    return list(reversed(lst))
