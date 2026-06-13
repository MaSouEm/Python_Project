#Import des noms du module
from tkinter import *

#Création d'un objet "fenêtre"
fenetre= Tk()
#Titre (Label)
titre= Label(fenetre, text = "L'informatique, c'est fantastique !")

# Affichage du titre
titre.pack()
fenetre.title("Calculatrice")
fenetre.minsize(400,600)
ecran=Entry(fenetre, width = 30, font=("Arial", 24),
            justify="right", #aligne le texte à droite comme une vraie calculatrice
            bd=10, #bordure
            bg="#f0f0f0")#crée la zone de saisie
ecran.pack()
# Ajout des autres widgets
btn= Button(fenetre, text="Test")
btn.pack()

# Démarrage de la boucle Tkinter (à placer à la fin !!!)
fenetre.mainloop()