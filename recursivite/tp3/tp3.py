# exo 1
# Question 1
def fibo0(n):
    """Renvoie le n-ième terme de la suite de Fibonacci."""
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo0(n - 1) + fibo0(n - 2)

test = fibo0(1)
#print(test)

# Question 2
# La fonction fibo1 est si lente pour des grandes valeurs de n car elle effectue de nombreux calculs redondants. 
# Par exemple, pour calculer fibo1(5), elle calcule fibo1(4) et fibo1(3), mais pour calculer fibo1(4), elle recalcule fibo1(3) et fibo1(2), 
# et ainsi de suite. Cela conduit à une explosion exponentielle du nombre d'appels récursifs.

# Question 3
def fibo1(n):
    """ 
    la fonction fibo2(n) elle renvoie, en plus de son résultat, le nombre total
    d'additions effectuées au cours du calcul. 
    """
    if n == 0:
        return 0, 0
    elif n == 1:
        return 1, 0
    else : 
        valeur1, addition1 = fibo1(n-1)
        valeur2, addition2 = fibo1(n - 2)
        return valeur1 + valeur2, addition1 + addition2 + 1
    
test1, count = fibo1(2)
#print(test1)
#print("Nombre d'additions pour fibo2(n):", count)

# Question 4
def fibo2(n):
    """
    fonction récursive fibo2(n) qui prend en
    paramètre un entier n >= 1 et qui renvoie directement le couple (fn-1, fn)
    """
    if n == 0:
        return 0, 0
    elif n == 1:
        return 1, 0
    else : 
        a, b = fibo2(n - 1)
        return b, a + b

test2 = fibo2(40)
#print(test2)

# Question 5
def fibo3(n, dico):
    """
    Fonction mémorisant dans un dictionnaire toutes les valeurs déjà calculées, et
    de passe ce dictionnaire en argument à la fonction. Lorsqu'on cherche fn, s'il est dans
    le dictionnaire (en relation avec la clé n), on renvoie immédiatement sa valeur, sinon on
    complète le dictionnaire.
    """
    if n in dico:
        return dico[n]
    else : 
        valeur1 = fibo3(n - 1, dico)
        valeur2 = fibo3(n - 2, dico)
        dico[n] = valeur1 + valeur2
        return dico[n]

d = {0: 0, 1: 1}
test3 = fibo3(5, d)
#print(test3)

#Question 6
def decomp_fibo(n):
    """
    Fonction décomposant un entier n >= 1 en une somme de termes de Fibonacci
    consécutifs distincts.
    """
    # Générer les nombres de Fibonacci jusqu'à n
    fibs = [0, 1]
    while True:
        next_fib = fibs[-1] + fibs[-2]
        if next_fib > n:
            break
        fibs.append(next_fib)
    
    # Décomposer n en somme de Fibonacci
    result = []
    i = len(fibs) - 1
    while n > 0:
        if fibs[i] <= n:
            result.append(fibs[i])
            n -= fibs[i]
        i -= 1
    
    return result

test4 = decomp_fibo(100)
print(test4)


#exo 2 : Suite de syracuse 
def vol(a):
    """
    calculant le temps de vol de la suite de Syracuse
    à partir du terme initial a fourni en paramètre.

    """
    n = a
    count = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
    return count


def temps_et_altitude1(a):
    """
    calculant le temps de vol et l'altitude maximale atteinte par la suite de Syracuse
    à partir du terme initial a fourni en paramètre.
    """
    n = a
    count = 0
    max_altitude = n
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
        if n > max_altitude:
            max_altitude = n
    return count, max_altitude
