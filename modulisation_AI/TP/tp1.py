import numpy as np
# Pour utiliser la fonction randint, qui génère des nombres
# entiers de façon aléatoire:
from random import randint,seed

# seed()
# print("Premier nombre aléatoire: {}".format(randint(0,100)))
# print("Deuxième nombre aléatoire: {}".format(randint(0,100)))

# seed(1)
# print("Premier nombre aléatoire: {}".format(randint(0,100)))
# print("Deuxième nombre aléatoire: {}".format(randint(0,100)))

# seed(2)
# # Les deux prochains appels vont retourner le même résultat que les deux précédents
# print("Premier nombre aléatoire: {}".format(randint(0,100)))
# print("Deuxième nombre aléatoire: {}".format(randint(0,100)))

# Un tableau de longueur 10, rempli d'entiers qui valent 0





# t = np.array([1,3,5,6,7,8,5,4,3])

# print(type(t),"\n",t)

# print ("--------------np.zeros(10, dtype=int)-------------------") 
# print (np.zeros(10, dtype=int))
# print ("-------------- np.full((3, 5), 3.14)-------------------")
# # Un tableau de taille 3x5 rempli de nombres à virgule flottante de valeur 1 np.ones((3, 5), dtype=float)
# # Un tableau 3x5 rempli de 3,14
# print (np.full((3, 5), 3.14))
# print ("------------np.arange(0, 20, 2)---------------------")
# # Un tableau rempli d'une séquence linéaire
# # commençant à 0 et qui se termine à 20, avec un pas de 2
# print (np.arange(0, 20, 2))
# print ("-------------np.random.random((3, 3)) --------------------")
# # Un tableau de 5 valeurs, espacées uniformément entre 0 et 1 np.linspace(0, 1, 5)
# print (np.random.random((3, 3))) # La matrice identité de taille 3x3
# # Essayez aussi "randint" et « normal"
# print ("------------np.eye(3)---------------------")
# print (np.eye(3)) # matrice identité



# # Il y a tout d'abord des opération mathématiques simples 
# x = np.arange(4)
# print("x =", x)
# print("x + 5 =", x + 5)
# print("x - 5 =", x - 5)
# print("x * 2 =", x * 2)
# print("x / 2 =", x / 2)
# print("x // 2 =", x // 2) # Division avec arrondissement print("1/x =", 1.0/x)
# x = [-2, -1, 1, 2]
# print("La valeur absolue: ", np.abs(x)) 
# print("Exponentielle: ", np.exp(x)) 
# print("Logarithme: ", np.log(np.abs(x))) 
# print ("--------------------------") 
# x = np.random.rand(3,3)
# print (x)
# print ("--------------------------") 
# print(x > 0.5) 
# y= np.where(x > 0.5, x, 0)
# print(y)



# L = np.random.random(100) 
# print (np.sum(L))
# M = np.random.random((3, 4))
# print(M)
# # Notez la syntax variable.fonction au lieu de
# # np.fonction(variable). Les deux sont possibles si
# # la variable est un tableau Numpy.
# print("La somme de tous les éléments de M: ", M.sum())
# print("Les sommes des colonnes de M: ", M.sum(axis=0))
# #- np.std pour calculer l'écart type, np.argmin pour trouver l'index du minimum
# #- np.percentile pour calculer des statistiques sur les éléments.
# a = np.array([0, 1, 2])
# b = np.array([5, 5, 5])
# print (a + b)
# M = np.ones((3, 3))
# print("M vaut: \n", M)
# print("M+a vaut: \n", M+a)
# x1=np.random.random(10)
# print(x1[:3]) # Les cinq premiers éléments
# print(x1[3:]) # Les éléments à partir de l'index 5
# print(x1[::2]) # Un élément sur deux
# #Pour inverser un tableau.
# print (x1[::-1]) # Pas négatif : le début et la fin du slice sont inversés.
# x = np.array([[1, 2, 3],[1, 2, 3]])
# y = np.array([[1, 2, 3],[1, 2, 3]])
# print(f"la concatunation donne :{np.concatenate[x, y]}")

# grid = np.array([[9, 8, 7], [6, 5, 4]])
# print (x)  
# print (grid)
# #Si les tableaux sont de dimension > 1, on peut utiliser soit vstack (vertical) ou hstack np.vstack([x, grid])
# print (np.hstack([x, grid [1:]])) # expliquer l’erreur
# print (np.column_stack(x )) # expliquer l’erreur

# plot renvoie un objet, que l'on pourra manipuler 
# plus tard pour personnaliser le graphique


import matplotlib.pyplot as plt
fig = plt.figure()
ax = plt.axes()
x = np.linspace(0, 10, 1000)
# ax.plot(x, np.sin(x))
# plt.show()


# Chanegr la taille de police par défaut 
#help(plt.rcParams)
#print (plt.rcParams.keys)
plt.rcParams.update({'font.size': 15})
fig = plt.figure()
ax = plt.axes()
# Couleur spécifiée par son nom, ligne solide
plt.plot(x, np.sin(x - 0), color='blue', linestyle='solid', label='bleu')
# Nom court pour la couleur, ligne avec des traits
plt.plot(x, np.sin(x - 1), color='g', linestyle='dashed', label='vert')
# Valeur de gris entre 0 et 1, des traits et des points
plt.plot(x, np.sin(x - 2), color='0.75', linestyle='dashdot', label='gris')
# Couleur spécifié en RGB, avec des points
plt.plot(x, np.sin(x - 3), color='#FF0000', linestyle='dotted', label='rouge')
# Les limites des axes, essayez aussi les arguments 'tight' et 'equal' 
# pour voir leur effet
plt.axis([-1, 11, -1.5, 1.5])
# Les labels
plt.title("Un exemple de graphe")
# La légende est générée à partir de l'argument label de la fonctio 
# plot. L'argument loc spécifie le placement de la légende 
plt.legend(loc='upper left')
# Titres des axes
ax = ax.set(xlabel='x', ylabel='sin(x)')
plt.show()
