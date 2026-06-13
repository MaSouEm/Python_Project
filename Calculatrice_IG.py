import tkinter as tk
#Création fenêtre principale
fenetre= tk.Tk() #crée fenêtre
fenetre.title("Calculatrice") #titre de la fenêtre
fenetre.resizable(False, False) #empêche de redimmensionner la page

#Partie affichage
#zone de texte en haut qui affiche les nombres et le résultat
ecran= tk.Entry( #crée la zone de saisie
    fenetre, #la fenêtre de l'écran
    width=16,
    font=("Arial", 24),
    justify="right", #aligne le texte à droite comme une vraie calculatrice
    bd=10, #bordure
    bg="#f0f0f0" #couleur de fond gris clair
)
ecran.grid(row=0, column=0, columnspan=4, padx=10, pady=10) #place l'écran en ligne 0, sur 4 colonnes avec marges

#Partie fonction
#Fonction qui est appelé quand on clic sur un bouton
def clic(valeur):
    ecran.insert(tk.END, valeur)  #ajoute la valeur à la fin du texte affiché sur l'écran

#Fonction qui est appelé quand on clic sur "C" (clean)
def effacer():
    ecran.delete(0, tk.END) #efface le texte à l'écran

#Fonction qui est appelé quand on clique sur "⌫"
def effacer_dernier():
    contenu= ecran.get() #récupère le texte actuel affiché sur l'écran
    ecran.delete(0, tk.END) #efface le texte
    ecran.insert(0, contenu[:-1]) #réinsère le texte sans le dernier caractère

ainloop()