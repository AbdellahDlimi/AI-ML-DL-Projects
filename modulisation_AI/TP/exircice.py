# Imports nécessaires
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Pandas version:", pd.__version__)

# Données de l'exercice 1
librairie = pd.DataFrame({
    'Livre': ['Python pour tous', 'Data Science', 'Machine Learning', 'Django Web', 'Python pour tous', 
              'Data Science', 'React JS', 'Machine Learning', 'Python pour tous', 'Django Web'],
    'Prix': [29.99, 45.50, 52.00, 38.75, 29.99, 45.50, 35.00, 52.00, 29.99, 38.75],
    'Quantité': [5, 3, 2, 4, 3, 2, 5, 1, 4, 3],
    'Catégorie': ['Programmation', 'Data', 'IA', 'Web', 'Programmation', 
                  'Data', 'Web', 'IA', 'Programmation', 'Web']
})

print("Données de la librairie :")
print(librairie)

print('\n\n')
# Question 1
print("Question 1") 
print(librairie.head(3))

print('\n\n')
# Question 2
print("Question 2") 
librairie['montant_total'] = librairie['Prix']* librairie['Quantité']
print(librairie)


print('\n\n')
# Question 3
print("Question 3") 
CA_totale  = librairie ['montant_total'].sum()
print(f'le chiffre daffaire est {CA_totale} DH')

print('\n\n')
# Question 4
print("Question 4") 
livre_max = ''
Q_max = 0 
for livre in librairie['Livre'].unique():
    total_livre = librairie[librairie['Livre']==livre ]['Quantité'].sum()
    if total_livre > Q_max:
        livre_max = livre
        Q_max = total_livre

print(f"Le livre le plus vendu est '{livre_max}' avec {Q_max} exemplaires vendus.")

print('\n\n')
# Question 5
print("Question 5") 

totaux_categorie = {}

for categorie in librairie['Catégorie'].unique():
    totale_quantite_categorie = librairie[librairie['Catégorie'] == categorie]['Quantité'].sum()
    totaux_categorie[categorie] = totale_quantite_categorie

categorie_trie = sorted(totaux_categorie.items(), key=lambda x: x[1], reverse=True)

for categorie, quantite in categorie_trie:
    print(f"{categorie} : {quantite}")
