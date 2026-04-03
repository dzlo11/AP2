from turtle import *

#exo 1

def courbe_koch(l, n):
	"""Fonction récursive à implémenter."""
	
	# Cas de base. Peut être modifié.
	if n == 0:
		forward(l)	
		return 1, l
	# Rajouter ici le reste du code...
	else:
		total_perim = 0
		total_seg = 0

		# Premier motif
		nb_seg, perim = courbe_koch(l/3, n-1)
		total_seg += nb_seg
		total_perim += perim

		left(90)

		# Deuxième motif
		nb_seg, perim = courbe_koch(l/3, n-1)
		total_seg += nb_seg
		total_perim += perim
		
		right(90)

		nb_seg, perim = courbe_koch(l/3, n-1)
		total_seg += nb_seg
		total_perim += perim

		right(90)
		nb_seg, perim = courbe_koch(l/4, n-1)
		total_seg += nb_seg
		total_perim += perim

		left(90)

		nb_seg, perim = courbe_koch(l/3, n-1)
		total_seg += nb_seg
		total_perim += perim

		left(90)

		nb_seg, perim = courbe_koch(l/3, n-1)
		total_seg += nb_seg
		total_perim += perim

		right(90)

		nb_seg, perim = courbe_koch(l/3, n-1)
		total_seg += nb_seg
		total_perim += perim

		return total_seg, total_perim


# création de la fenêtre
hauteur = 500
largeur = 900
setup(largeur, hauteur)

# réglages de la tortue
speed(0)  # vitesse (0 = vitesse max)
hideturtle()  # cacher la tortue

# placement de la tortue en bas à gauche de la fenêtre
penup()  # on relève le stylo
setpos(-largeur/2, -hauteur/2 + 20)  # placement de la tortue
pendown()  # on abaisse le stylo

# tracé de la courbe
print(courbe_koch(largeur, 4))

# attendre un clic avant de fermer la fenêtre
exitonclick()

#exo 2

