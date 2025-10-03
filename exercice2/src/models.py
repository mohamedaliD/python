import json
import csv


class Livre:
    def __init__(self, titre, auteur, ISBN):
        self.titre = titre
        self.auteur = auteur 
        self.ISBN = ISBN


class LivreNumerique(Livre):
    def __init__(self, titre, auteur, ISBN, taille_fichier):
        super().__init__(titre, auteur, ISBN)
        self.taille_fichier = taille_fichier



class Bibliotheque:
    def __init__(self, nom):
        self.nom = nom
        self.liste_livres = []  

    def ajout_livre(self, livre):
        self.liste_livres.append(livre)
    
    def recherche_titre(self, titre):
        trouve = False
        for livre in self.liste_livres:
            if titre.lower() in livre.titre.lower():
                print(f"Livre trouvé : {livre.titre}, par {livre.auteur}")
                trouve = True
        if not trouve:
            print("Aucun livre trouvé avec ce titre.")
    
    def __str__(self):
        if not self.liste_livres:
            return f"Bibliothèque '{self.nom}' est vide."
        livres_str = "\n".join(
            f"- {livre.titre} {livre.auteur} ({livre.ISBN})" 
            for livre in self.liste_livres
        )
        return f"Bibliothèque '{self.nom}' contient les livres suivants:\n{livres_str}"
    
    def supprimer_ISBN(self, ISBN):
        for livre in self.liste_livres:
            if ISBN == livre.ISBN:
                self.liste_livres.remove(livre)
                print(f"Livre avec ISBN {ISBN} supprimé.")
                return
        print("Aucun livre trouvé avec ce ISBN.")

   
    
